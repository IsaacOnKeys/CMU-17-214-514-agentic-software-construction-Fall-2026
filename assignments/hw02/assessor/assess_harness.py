"""Run an external learner harness against calibrated correct/broken core targets.

Use a JSON argv list, never a shell command string. Capability choices need their
own checkpoint-specific independent controls, as described in README.md.
"""
import argparse
import json
import os
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path


def main(unit=None):
    unit=unit or Path(__file__).resolve().parents[1]
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--command-json',required=True,help='JSON argv list; BASE_URL and CORE_ONLY are supplied via env')
    p.add_argument('--base-template',default='http://127.0.0.1:{port}')
    p.add_argument('--host',default='127.0.0.1')
    p.add_argument('--cwd',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    args=p.parse_args()
    command=json.loads(args.command_json)
    if not isinstance(command,list) or not command or not all(isinstance(s,str) for s in command):p.error('Command must be nonempty JSON string array')
    logs=args.output.with_name(args.output.stem+'-logs')
    if args.output.exists() or logs.exists():p.error('Use a new result/log path; existing assessment evidence will not be overwritten')
    logs.mkdir(parents=True)
    mutations=['none','duplicate-name','dm-leak','reverse-order']
    if unit.name=='hw03':mutations+=['private-visible','hard-delete']
    results=[]
    with tempfile.TemporaryDirectory() as temp:
        for mutation in mutations:
            with socket.socket() as sock:
                sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
            with open(logs/f'{mutation}.log','w',encoding='utf-8') as log:
                proc=subprocess.Popen([sys.executable,str(unit/'assessor/control_server.py'),'--host',args.host,'--port',str(port),'--db',str(Path(temp)/(mutation+'.sqlite')),'--mutation',mutation],stdout=log,stderr=log)
                try:
                    healthy=False
                    for _ in range(100):
                        if proc.poll() is not None:break
                        try:
                            with urllib.request.urlopen(f'http://127.0.0.1:{port}/api/health',timeout=.5) as response:healthy=response.status==200
                            if healthy:break
                        except OSError:time.sleep(.05)
                    if not healthy:
                        results.append(dict(control=mutation,result='blocked',reason='Control did not start'));continue
                    env={**os.environ,'BASE_URL':args.base_template.format(port=port),'CORE_ONLY':'1'}
                    try:
                        run=subprocess.run(command,cwd=args.cwd,env=env,capture_output=True,text=True,timeout=300)
                        # Save only reviewer-held output; harness must never print secrets.
                        log.write(run.stdout+'\n'+run.stderr)
                        accepted=run.returncode==0
                        results.append(dict(control=mutation,harnessExit=run.returncode,result='pass' if accepted==(mutation=='none') else 'fail'))
                    except subprocess.TimeoutExpired:
                        results.append(dict(control=mutation,result='fail',reason='Harness exceeded 300 seconds'))
                finally:
                    proc.terminate()
                    try:proc.wait(5)
                    except subprocess.TimeoutExpired:proc.kill();proc.wait()
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(dict(label='reconstructed core controls only',results=results),indent=2),encoding='utf-8')
    print(json.dumps(results,indent=2))
    raise SystemExit(0 if all(r['result']=='pass' for r in results) else 1)


if __name__=='__main__':main()

"""Reconstructed proxy/DM burst check with a recorded, reversible replica stop."""
import argparse
import concurrent.futures
import importlib.util
import json
import secrets
import subprocess
import time
import urllib.request
from pathlib import Path
spec=importlib.util.spec_from_file_location('core_checks',Path(__file__).resolve().parents[2]/'hw02/assessor/check_api.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--base',required=True)
p.add_argument('--notify',required=True)
p.add_argument('--expected-replicas',type=int,default=4)
p.add_argument('--stop-container',required=True,help='Exact running api container in the dedicated assessment stack')
p.add_argument('--compose-project',required=True)
args=p.parse_args()
checks=module.Checks(args.base)
prefix=secrets.token_hex(8)
_,a=checks.call('POST','/api/users',dict(name='a'+prefix,password='password1'))
_,b=checks.call('POST','/api/users',dict(name='b'+prefix,password='password1'))
_,dm=checks.call('POST','/api/dms',{'userId':b['user']['id']},a['token'])
route='/api/dms/'+dm['id']+'/messages'
upstreams=set()
for _ in range(100):
    with urllib.request.urlopen(args.base.rstrip('/')+'/api/health',timeout=5) as response:
        value=response.headers.get('X-Upstream')
        if value:upstreams.add(value)
checks.check('v3 proxy reaches every replica',len(upstreams),args.expected_replicas)
info=json.loads(subprocess.check_output(['docker','inspect',args.stop_container],text=True))[0]
labels=info['Config'].get('Labels',{})
if not info['State']['Running'] or labels.get('com.docker.compose.service')!='api' or labels.get('com.docker.compose.project')!=args.compose_project:
    raise SystemExit('Refusing to stop a container outside the named running assessment api stack')
started=time.monotonic()
def wave(numbers):
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
        return list(pool.map(lambda n:checks.call('POST',route,{'text':'burst-'+str(n)},a['token']),numbers))
results=wave(range(25))
subprocess.run(['docker','stop','--time','2',args.stop_container],check=True,capture_output=True)
try:
    # Allow Docker DNS to remove the stopped replica before the next wave.
    time.sleep(2)
    results+=wave(range(25,100))
finally:
    subprocess.run(['docker','start',args.stop_container],check=True,capture_output=True)
print(json.dumps(dict(event='replica_stopped_and_restored',container=args.stop_container,project=args.compose_project)))
checks.check('v3 accepts 100-DM burst',all(status==201 for status,_ in results),True)
ids={body['id'] for status,body in results if status==201}
checks.check('v3 no duplicate message IDs',len(ids),100)
deadline=started+30
received=[]
delivered=[]
while time.monotonic()<deadline:
    with urllib.request.urlopen(args.notify.rstrip('/')+'/received',timeout=5) as response:
        received=json.load(response)['received']
    delivered=[(m,r['userId']) for r in received if r['deliveredAt'] for m in r['messageIds'] if m in ids]
    if len({m for m,u in delivered if u==b['user']['id']})==100:
        break
    time.sleep(.25)
checks.check('v3 recipient delivery bound',{m for m,u in delivered if u==b['user']['id']},ids)
checks.check('v3 notification recipients',all(u==b['user']['id'] for m,u in delivered),True)
checks.check('v3 notification deduplication',len(delivered),len(set(delivered)))
page=checks.call('GET',route+'?limit=100',token=b['token'])[1]['messages']
checks.check('v3 acknowledged messages survive replica loss',{m['id'] for m in page},ids)
checks.check('v3 total sequence order',[m['seq'] for m in page],sorted({m['seq'] for m in page}))
for result in checks.results:print(json.dumps(result))
raise SystemExit(1 if any(r['result']=='fail' for r in checks.results) else 0)

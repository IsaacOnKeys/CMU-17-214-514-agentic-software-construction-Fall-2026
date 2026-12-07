"""Send only nonsecret immutable image metadata through SSM, wait for exit status."""
import json
import os
import re
import subprocess
import time
image = os.environ['STACK_IMAGE']
instance = os.environ['INSTANCE_ID']
region = os.environ['AWS_REGION']
if not re.fullmatch(r'ghcr\.io/[a-z0-9_./-]+@sha256:[a-f0-9]{64}', image) or not re.fullmatch(r'i-[a-f0-9]+', instance):
    raise SystemExit('Invalid immutable image or instance ID')
commands = [
    'set -eu', 'cd /opt/selfstudy', f'docker pull {image}',
    f'cid=$(docker create {image})',
    'trap \'docker rm "$cid" >/dev/null\' EXIT',
    'docker cp "$cid:/stack/." /opt/selfstudy/',
    'bash /opt/selfstudy/remote-deploy.sh',
]
args = ['aws', '--region', region, 'ssm', 'send-command', '--instance-ids', instance, '--document-name', 'AWS-RunShellScript', '--parameters', json.dumps({'commands':commands}), '--output','json']
command_id = json.loads(subprocess.check_output(args, text=True))['Command']['CommandId']
deadline = time.monotonic()+360
while time.monotonic() < deadline:
    result = subprocess.run(['aws','--region',region,'ssm','get-command-invocation','--instance-id',instance,'--command-id',command_id,'--output','json'], capture_output=True, text=True)
    if result.returncode == 0:
        status = json.loads(result.stdout)['Status']
        if status == 'Success':
            print('SSM deployment completed; external health verification is next.')
            raise SystemExit(0)
        if status in ('Cancelled','TimedOut','Failed','Cancelling'):
            raise SystemExit('SSM deploy failed. Inspect redacted managed-node logs; no credentials printed here.')
    time.sleep(3)
raise SystemExit('Timed out waiting for SSM deployment')

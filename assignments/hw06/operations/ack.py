"""Send an evidence-based acknowledgment without printing the keyed service URL."""
import argparse
import json
import os
import urllib.error
import urllib.request
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--request-id',required=True)
p.add_argument('--observed-at',required=True,help='UTC ISO-8601 timestamp from real telemetry')
p.add_argument('--symptom',required=True,help='Short symptom summary; never a secret')
p.add_argument('--message-id',action='append',default=[])
args=p.parse_args()
base=os.environ.get('NOTIFY_URL')
if not base:raise SystemExit('Set NOTIFY_URL securely in the environment; never pass it in command arguments')
payload=json.dumps(dict(requestId=args.request_id,observedAt=args.observed_at,symptom=args.symptom,messageIds=args.message_id)).encode()
try:
    request=urllib.request.Request(base.rstrip('/')+'/ack',data=payload,headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(request,timeout=10) as response:
        value=json.load(response)
    print(json.dumps({k:value[k] for k in ('ackId','receivedAt')}))
except (OSError,ValueError,KeyError):
    raise SystemExit('Acknowledgment failed. Inspect redacted service/status evidence; URL omitted.')

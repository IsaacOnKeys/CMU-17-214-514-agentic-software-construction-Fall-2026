"""Check required structured-log fields and keyed-URL leakage without printing secrets."""
import argparse
import json
import os
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('files',nargs='+',type=Path)
args=p.parse_args()
failures=[];dm=0;attempts=0
secret=os.environ.get('NOTIFY_URL')
for path in args.files:
    for line_no,line in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
        label=f'{path.name}:{line_no}'
        if secret and (secret in line or secret.rstrip('/').split('/')[-1] in line):
            failures.append(label+': secret detected (redacted)')
            continue
        try:
            record=json.loads(line)
            if not all(record.get(k) for k in ('timestamp','level','requestId','event')):
                failures.append(label+': missing timestamp/level/requestId/event')
            if record.get('event')=='dm_accepted':
                dm+=1
                if not record.get('messageId'):failures.append(label+': missing messageId')
            if record.get('event')=='notification_attempt':
                attempts+=1
                if not record.get('userId') or not record.get('messageIds') or not record.get('outcome'):
                    failures.append(label+': missing userId/messageIds/outcome')
        except (ValueError,AttributeError):failures.append(label+': invalid JSON object')
if not dm:failures.append('No accepted-DM records')
if not attempts:failures.append('No notification-attempt records')
print(json.dumps(dict(result='fail' if failures else 'pass',dmRecords=dm,notificationAttempts=attempts,findings=failures),indent=2))
raise SystemExit(1 if failures else 0)

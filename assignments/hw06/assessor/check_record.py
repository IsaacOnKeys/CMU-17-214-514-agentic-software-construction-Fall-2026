"""Summarize private service evidence; never infer a complete live block from a counter."""
import argparse
import json
import sqlite3
from datetime import datetime
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--db',type=Path,required=True)
p.add_argument('--plan',type=Path,required=True)
p.add_argument('--start',required=True,help='Actual registered block start, ISO-8601 with timezone')
p.add_argument('--end',required=True,help='Actual registered block end, ISO-8601 with timezone')
args=p.parse_args()
start,end=(datetime.fromisoformat(x.replace('Z','+00:00')) for x in (args.start,args.end))
if start.tzinfo is None or end.tzinfo is None:p.error('Timezone is required')
duration=(end-start).total_seconds()
connection=sqlite3.connect(args.db.resolve().as_uri()+'?mode=ro',uri=True)
connection.row_factory=sqlite3.Row
origin=float(connection.execute("SELECT value FROM meta WHERE key='start'").fetchone()['value'])
plan=json.loads(args.plan.read_text(encoding='utf-8'))
events=[dict(row) for row in connection.execute('SELECT * FROM events ORDER BY seq') if start<=datetime.fromisoformat(row['time'].replace('Z','+00:00'))<=end]
acks=[row for row in events if row['kind']=='ack']
degraded=[row for row in events if row['kind'] in ('accepted','failed') and json.loads(row['details']).get('mode') in ('latency','error','silent')]
matched=[]
for ack in acks:
    elapsed=datetime.fromisoformat(ack['time'].replace('Z','+00:00')).timestamp()-origin
    matched.append(dict(seq=ack['seq'],inScheduledDegradation=any(e['startSec']<=elapsed<e['startSec']+e['durationSec'] for e in plan)))
print(json.dumps(dict(label='assessor-only evidence summary',durationSeconds=duration,durationMeetsMinimum=duration>=12600,events=len(events),degradedRequests=len(degraded),acknowledgments=matched,requiredHumanReview=['Match symptoms and alert evidence to service events; an ack inside a fault interval alone is insufficient','Use raw traffic start/stop/DM events and monitoring/deploy health evidence to establish continuous live operation','Match every running commit to full pipeline, exact deployed health and secret/dependency probe evidence','Read report trace and impact against actual private deliveries; retain missed/false detections']),indent=2))

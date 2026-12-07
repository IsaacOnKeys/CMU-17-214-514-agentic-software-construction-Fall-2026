"""Combine independently reviewed HW2 scenarios with fixed core actions; no LLM required."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--capability-replay', required=True, type=Path)
p.add_argument('--output', required=True, type=Path)
args = p.parse_args()
cap = json.loads(args.capability_replay.read_text(encoding='utf-8'))
if set(cap.get('capabilities', [])) != {'unseen', 'recent-activity'} or not cap.get('steps'):
    p.error('Provide reviewed scenarios covering unseen and recent-activity, with nonempty steps')
if args.output.exists():
    p.error('Output must not already exist; do not overwrite a frozen client')
core = [
 dict(name='create owner',method='POST',path='/api/users',body=dict(name='a_${run}',password='password1'),status=201,save=dict(owner='token',ownerId='user.id')),
 dict(name='create reader',method='POST',path='/api/users',body=dict(name='b_${run}',password='password1'),status=201,save=dict(reader='token',readerId='user.id')),
 dict(name='create channel',method='POST',path='/api/channels',token='${owner}',body=dict(name='c_${run}'),status=201,save=dict(channel='id')),
 dict(name='post v1',method='POST',path='/api/channels/${channel}/messages',token='${owner}',body=dict(text='client baseline'),status=201,save=dict(message='id'),equals={'seq':1}),
 dict(name='read v1',path='/api/channels/${channel}/messages',token='${reader}',status=200,equals={'messages.0.text':'client baseline'}),
]
for step in cap['steps']:
    if not step.get('name') or not step.get('path') or 'status' not in step or not any(k in step for k in ('equals', 'nonempty')):
        p.error('Every capability step needs name/path/status and a real response assertion')
args.output.mkdir(parents=True)
shutil.copyfile(Path(__file__).with_name('replay.mjs'), args.output / 'client.mjs')
(args.output / 'scenarios.json').write_text(json.dumps(dict(steps=core+cap['steps']), indent=2), encoding='utf-8')
hashes = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in args.output.iterdir()}
(args.output / 'frozen-sha256.json').write_text(json.dumps(hashes, indent=2), encoding='utf-8')
print('Created v1 client. Retain an independent immutable copy and run node client.mjs --base <URL>.')

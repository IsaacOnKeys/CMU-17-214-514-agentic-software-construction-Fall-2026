"""Prepare nonlive, isolated security probes; never edits a learner tree or pushes."""
import argparse
import json
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--output',type=Path,required=True)
p.add_argument('--kind',choices=['synthetic-secret','critical-dependency'],required=True)
args=p.parse_args()
if args.output.exists():p.error('Use a new empty output path outside the learner branch')
args.output.mkdir(parents=True)
if args.kind=='synthetic-secret':
    # Syntactically recognizable but never issued, authorized, or used as a credential.
    value='ghp_'+'aB3dE6gH9jK2mN5pQ8sT1vW4yZ7cF0iL3oR6'
    (args.output/'probe.txt').write_text('token='+value+'\n',encoding='utf-8')
else:
    (args.output/'package.json').write_text(json.dumps(dict(name='isolated-nonexecuted-audit-probe',version='1.0.0',private=True,dependencies={'vm2':'3.9.16'}),indent=2),encoding='utf-8')
print('Created isolated, nonexecuted probe. Confirm current audit classification before testing; never run the vulnerable dependency. No branch or remote was changed.')

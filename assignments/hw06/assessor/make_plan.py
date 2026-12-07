"""Create a private real-time fault schedule; no secrets or timing printed."""
import argparse
import json
import secrets
from pathlib import Path
p = argparse.ArgumentParser()
p.add_argument('--output', type=Path, required=True)
args = p.parse_args()
plan = []
for low, mode in [(900, 'latency'), (4200, 'error'), (7800, 'silent')]:
    plan.append(dict(startSec=low + secrets.randbelow(600), durationSec=300, mode=mode, delaySec=3))
args.output.parent.mkdir(parents=True, exist_ok=True)
with args.output.open('x', encoding='utf-8') as f:
    json.dump(plan, f, indent=2)
print('Created private fault schedule. Do not copy it into learner evidence.')

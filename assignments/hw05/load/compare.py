"""Compare three trials per replica count; reject incompatible/short measurements."""
import argparse
import json
import statistics
from pathlib import Path
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('files', nargs='+', type=Path)
args = p.parse_args()
groups = {1: [], 2: [], 4: []}
valid = True
configuration = None
for path in args.files:
    r = json.loads(path.read_text(encoding='utf-8'))
    if r['replicas'] not in groups:
        p.error('Unknown replica count')
    groups[r['replicas']].append(r['requestsPerSecond'])
    valid &= r['acceptanceEligible'] and r['distributionPass'] and r['errorRate'] <= .01
    if configuration is None:
        configuration = r['configuration']
    valid &= configuration == r['configuration']
valid &= all(len(values) == 3 for values in groups.values())
medians = {n: statistics.median(values) if values else 0 for n, values in groups.items()}
ratios = {f'{a}->{b}': medians[b] / medians[a] if medians[a] else 0 for a,b in [(1,2),(2,4)]}
passed = bool(valid and all(r >= 1.25 for r in ratios.values()))
print(json.dumps(dict(result='pass' if passed else 'fail', medians=medians, ratios=ratios, inputsValid=bool(valid)), indent=2))
raise SystemExit(0 if passed else 1)

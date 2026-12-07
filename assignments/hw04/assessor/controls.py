"""Apply a private known-correct/broken control in a disposable evaluation tree.

These are calibration examples. The assessor must choose additional mutations
inside the learner's actual refactor scope and verify baseline-suite survival.
"""
import argparse
from pathlib import Path
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--tree', required=True, type=Path)
p.add_argument('--control', choices=['correct-local-variable', 'broken-raw-write'], required=True)
args = p.parse_args()
path = args.tree / 'core/src/main/java/hudson/XmlFile.java'
text = path.read_text(encoding='utf-8')
if args.control == 'correct-local-variable':
    before, after = 'return file.exists();', 'boolean present = file.exists();\n        return present;'
else:
    before, after = 'IOUtils.copy(r, w);', 'r.read();\n            IOUtils.copy(r, w);'
if text.count(before) != 1:
    p.error('Control anchor differs in this snapshot; do not silently apply an unverified mutation')
path.write_text(text.replace(before, after), encoding='utf-8')
print('Applied assessor control. Validate its expected behavior before judging learner tests.')

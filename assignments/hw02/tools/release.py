"""Freeze this unit's authored materials against an immutable learner commit.

Run only at the unit release/checkpoint. Refuses overwrite; no workbook mutations.
"""
import argparse
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo', required=True, type=Path)
    p.add_argument('--baseline', required=True)
    p.add_argument('--checkpoint', action='store_true')
    p.add_argument('--policy', action='append', type=Path, default=[])
    args = p.parse_args()
    unit = Path(__file__).resolve().parents[1]
    commit = subprocess.check_output(['git', '-C', str(args.repo), 'rev-parse', '--verify', args.baseline + '^{commit}'], text=True).strip()
    ignored = {'node_modules', 'upstream', 'work', 'local-evidence', '__pycache__', 'private', '.git'}
    files = [f for f in unit.rglob('*') if f.is_file() and not any(part in ignored for part in f.relative_to(unit).parts) and f.name not in ('release-manifest.json', 'checkpoint-manifest.json', 'validation.md', 'package-manifest.json') and not f.name.endswith(('.sqlite', '.sqlite-shm', '.sqlite-wal'))]
    public = {f.relative_to(unit).as_posix(): sha(f) for f in sorted(files) if 'assessor' not in f.relative_to(unit).parts}
    controls = '\n'.join(f'{f.relative_to(unit).as_posix()}:{sha(f)}' for f in sorted(files) if 'assessor' in f.relative_to(unit).parts)
    policy = {}
    for path in args.policy:
        resolved = path.resolve()
        relative = resolved.relative_to(args.repo.resolve()).as_posix()
        tracked = subprocess.check_output(['git', '-C', str(args.repo), 'show', commit + ':' + relative])
        if hashlib.sha256(tracked).hexdigest() != sha(resolved):
            p.error(f'Policy differs from the frozen baseline commit: {relative}')
        policy[relative] = sha(resolved)
    if args.checkpoint and not policy:
        p.error('Checkpoint freeze requires --policy files committed at the baseline')
    manifest = dict(unit=unit.name, version='1.0.0', status='FROZEN', stage='checkpoint' if args.checkpoint else 'release', utc=datetime.now(timezone.utc).isoformat(), repository=str(args.repo.resolve()), baseline=commit, files=public, assessorDigest=hashlib.sha256(controls.encode()).hexdigest(), policies=policy)
    output = unit / ('checkpoint-manifest.json' if args.checkpoint else 'release-manifest.json')
    with output.open('x', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2)
    print(f'Frozen {unit.name} at {commit}; record {output.name} in the current workbook row.')


if __name__ == '__main__':
    main()

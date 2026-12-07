"""Create a fresh private learner tree from the exact full-history archive."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path
UNIT = Path(__file__).resolve().parents[1]
COMMIT = 'ce61ddbf36650c15c4567ccd5d5215d43eaea99f'


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args], text=True).strip()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, default=UNIT / 'work/jenkins')
    args = p.parse_args()
    archive = UNIT / 'upstream/jenkins'
    if not archive.exists():
        p.error('Missing archive; run the exact full clone command in setup.md first')
    if git(archive, 'rev-parse', 'jenkins-2.568.1^{commit}') != COMMIT or git(archive, 'rev-parse', '--is-shallow-repository') != 'false':
        p.error('Archive must match the pinned commit with full reachable history')
    if args.output.exists():
        p.error('Output exists; refusing to overwrite learner work')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['git', 'clone', '--no-hardlinks', str(archive), str(args.output)], check=True)
    subprocess.run(['git', '-C', str(args.output), 'checkout', '-b', 'selfstudy-hw04', COMMIT], check=True)
    subprocess.run(['git', '-C', str(args.output), 'remote', 'remove', 'origin'], check=True)
    for source in (UNIT / 'templates').glob('*.md'):
        shutil.copyfile(source, args.output / source.name)
    (args.output / 'SELFSTUDY-SOURCE.json').write_text(json.dumps(dict(label='reconstructed course scaffolds', upstream=COMMIT, tag='jenkins-2.568.1'), indent=2), encoding='utf-8')
    subprocess.run(['git', '-C', str(args.output), 'add', '--', *[s.name for s in (UNIT / 'templates').glob('*.md')], 'SELFSTUDY-SOURCE.json'], check=True)
    subprocess.run(['git', '-C', str(args.output), 'commit', '-m', 'Add reconstructed HW4 course scaffolds'], check=True)
    subprocess.run(['git', '-C', str(args.output), 'tag', 'hw4-start'], check=True)
    print('Prepared hw4-start with no remote. Add only your private learner remote at the release trigger.')


if __name__ == '__main__':
    main()

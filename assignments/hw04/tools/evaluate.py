"""Copy only the permitted submitted diff into a clean exact-tag Jenkins tree."""
import argparse
import io
import json
import subprocess
import tarfile
from pathlib import Path, PurePosixPath
UNIT = Path(__file__).resolve().parents[1]
COMMIT = 'ce61ddbf36650c15c4567ccd5d5215d43eaea99f'
FILES = {'hudson/XmlFile.java', 'hudson/util/XStream2.java', 'hudson/util/XStream2SecurityUtils.java',
         'hudson/util/RobustCollectionConverter.java', 'hudson/util/RobustMapConverter.java',
         'hudson/util/RobustReflectionConverter.java', 'hudson/util/AtomicFileWriter.java',
         'hudson/diagnosis/OldDataMonitor.java'}
PREFIX = 'core/src/main/java/'


def allowed_source(path, status='M'):
    new_helper = status == 'A' and PurePosixPath(path).suffix == '.java' and str(PurePosixPath(path).parent) in {PREFIX+'hudson', PREFIX+'hudson/util', PREFIX+'hudson/diagnosis'}
    return path.startswith(PREFIX) and (path[len(PREFIX):] in FILES or path.startswith(PREFIX+'hudson/util/xstream/') or path.startswith(PREFIX+'jenkins/util/xstream/') or new_helper)


def allowed_test(path):
    return any(path.startswith(prefix) for prefix in ('core/src/test/java/', 'core/src/test/resources/', 'test/src/test/java/', 'test/src/test/resources/')) and PurePosixPath(path).name != 'junit-platform.properties' and 'META-INF' not in PurePosixPath(path).parts


def git_bytes(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo', required=True, type=Path)
    p.add_argument('--commit', required=True)
    p.add_argument('--output', required=True, type=Path)
    p.add_argument('--run', action='store_true', help='Build and run required suites (JDK21/25 + Maven required)')
    args = p.parse_args()
    if args.output.exists():
        p.error('Output must be absent; no existing tree will be deleted')
    commit = git_bytes(args.repo, 'rev-parse', '--verify', args.commit+'^{commit}').decode().strip()
    archive = git_bytes(args.repo, 'archive', COMMIT)
    args.output.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(args.output, filter='data')
    changes = git_bytes(args.repo, 'diff', '--name-status', '--no-renames', '-z', COMMIT, commit).decode().split('\0')
    copied, ignored = [], []
    for index in range(0, len(changes)-1, 2):
        status, path = changes[index:index+2]
        target = args.output / path
        if not target.resolve().is_relative_to(args.output.resolve()):
            p.error('Unsafe path in diff')
        if allowed_source(path, status) or status == 'A' and allowed_test(path):
            if status == 'D':
                target.unlink(missing_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(git_bytes(args.repo, 'show', commit+':'+path))
            copied.append(path)
        else:
            ignored.append(path)
    report = dict(base=COMMIT, assessedCommit=commit, copied=copied, ignored=ignored, checks=[])
    commands = [['mvn','-am','-pl','war,bom','-Pquick-build','clean','install'], ['mvn','-pl','core','test'], ['mvn','-pl','test','-Dtest=XStream2Security383Test,XStream2AnnotationTest,OldDataMonitorTest','test']]
    if args.run:
        for index, command in enumerate(commands):
            with (args.output / f'evaluation-{index}.log').open('w', encoding='utf-8') as log:
                result = subprocess.run(command, cwd=args.output, stdout=log, stderr=subprocess.STDOUT)
            report['checks'].append(dict(command=command, exit=result.returncode))
            if result.returncode:
                break
    else:
        report['checks'] = [dict(command=c, result='unassessed') for c in commands]
    (args.output / 'evaluation.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report, indent=2))
    raise SystemExit(1 if any(c.get('exit',0) != 0 for c in report['checks']) else 0)


if __name__ == '__main__':
    main()

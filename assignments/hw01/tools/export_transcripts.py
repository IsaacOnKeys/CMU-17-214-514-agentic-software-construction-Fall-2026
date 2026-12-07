"""Copy an explicitly selected, reviewed transcript; no automatic history scanning."""
import argparse
import shutil
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--source',type=Path,required=True)
p.add_argument('--output',type=Path,required=True)
p.add_argument('--reviewed-for-secrets',action='store_true',required=True)
a=p.parse_args()
if not a.source.is_file() or a.output.exists():p.error('Source must exist and output must not exist')
a.output.parent.mkdir(parents=True,exist_ok=True)
with a.source.open('rb') as src,a.output.open('xb') as dst:shutil.copyfileobj(src,dst)
print('Copied selected transcript. Record tool/model, time range and any redactions without printing private content.')

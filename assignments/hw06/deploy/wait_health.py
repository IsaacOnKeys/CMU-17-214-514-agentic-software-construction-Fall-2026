"""Wait for the exact built commit; never print response bodies or credentialed URLs."""
import argparse
import json
import time
import urllib.request
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--url', required=True)
p.add_argument('--commit', required=True)
p.add_argument('--timeout', type=float, default=240)
args = p.parse_args()
deadline = time.monotonic() + args.timeout
while time.monotonic() < deadline:
    try:
        with urllib.request.urlopen(args.url, timeout=5) as r:
            data = json.load(r)
            if data.get('ok') is True and data.get('x_commit') == args.commit:
                print('Deployed health reports exact expected commit.')
                raise SystemExit(0)
    except (OSError, ValueError):
        pass
    time.sleep(min(2, max(0, deadline - time.monotonic())))
print('Timed out waiting for the deployed commit.')
raise SystemExit(1)

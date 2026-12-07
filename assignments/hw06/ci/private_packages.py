"""Fail if any published GHCR package is public or cannot be verified."""
import json
import os
import urllib.error
import urllib.request
owner, repository = os.environ['PACKAGE_REPOSITORY'].lower().split('/')
for suffix in ('api', 'traffic', 'stack'):
    verified = False
    for prefix in (f'orgs/{owner}', 'user'):
        request = urllib.request.Request(f'https://api.github.com/{prefix}/packages/container/{repository}-{suffix}', headers={'Authorization': 'Bearer '+os.environ['GH_TOKEN'], 'Accept': 'application/vnd.github+json'})
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                package = json.load(response)
            if package.get('visibility') != 'private':
                raise SystemExit('Published package must be private; deployment blocked.')
            verified = True
            break
        except urllib.error.HTTPError as error:
            if error.code not in (403,404):
                raise SystemExit('Package visibility verification failed; deployment blocked.')
    if not verified:
        raise SystemExit('Cannot verify private package visibility; configure package permissions before deployment.')
print('All three GHCR packages verified private.')

"""Learner-owned harness: replace this fail-closed scaffold with real checks."""
import json
import sys
print(json.dumps(dict(group='core',check='harness implementation',result='incomplete')))
sys.exit(2)

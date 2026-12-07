#!/usr/bin/env bash
# Runs on the managed instance as root, via SSM. Never turn on shell tracing.
set -euo pipefail
cd /opt/selfstudy
test -s runtime.env || { echo 'Missing protected runtime.env'; exit 1; }
test "$(stat -c '%a' runtime.env)" = 600 || { echo 'runtime.env must be mode 600'; exit 1; }
docker compose --env-file release.env -f compose.production.yaml config --quiet
docker compose --env-file release.env -f compose.production.yaml pull
docker compose --env-file release.env -f compose.production.yaml up -d --remove-orphans
# The pipeline performs an external TLS health wait after SSM exits.

#!/usr/bin/env bash
# Run through an approved Session Manager session on the managed instance.
# This collects real evidence; it does not fabricate or declare a passing block.
set -euo pipefail
cd /opt/selfstudy
install -d -m 700 evidence
stamp=$(date -u +%Y%m%dT%H%M%SZ)
destination="evidence/$stamp"
install -d -m 700 "$destination"
docker compose --env-file release.env -f compose.production.yaml --profile operating logs --no-color --timestamps > "$destination/compose.log" 2>&1
docker compose --env-file release.env -f compose.production.yaml --profile operating ps --format json > "$destination/processes.json"
cp release.env "$destination/release.env"
date -u +%Y-%m-%dT%H:%M:%SZ > "$destination/captured-at.txt"
# Do not copy runtime.env, docker auth configuration, environment dumps or private keys.
tar -czf "evidence/$stamp.tar.gz" -C evidence "$stamp"
sha256sum "evidence/$stamp.tar.gz" > "evidence/$stamp.tar.gz.sha256"
systemd-run --unit=hw06-evidence --property=RuntimeMaxSec=900 /usr/bin/python3 -m http.server 8008 --bind 127.0.0.1 --directory /opt/selfstudy/evidence
echo "Snapshot $stamp is ready on loopback port 8008 for a Session Manager port-forward. Stop the transient server after retrieval."

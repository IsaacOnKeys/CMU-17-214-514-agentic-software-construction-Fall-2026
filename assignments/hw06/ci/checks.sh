#!/usr/bin/env bash
# Reconstructed Node baseline; adapt commands to your chosen stack in a reviewed ADR.
set -euo pipefail
npm ci
npm test
npm run check
# Do not append '|| true': a critical finding must block deployment.
npm audit --audit-level=critical
docker run --rm -v "$PWD:/repo:ro" ghcr.io/gitleaks/gitleaks:v8.30.1 git /repo --redact=100 --exit-code 1

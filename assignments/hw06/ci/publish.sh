#!/usr/bin/env bash
set -euo pipefail
test -n "$BUILD_COMMIT" && test -n "$PUBLIC_HOSTNAME"
registry="ghcr.io/${REPOSITORY,,}"
printf '%s' "$GH_TOKEN" | docker login ghcr.io --username "$REGISTRY_USER" --password-stdin
docker build --build-arg BUILD_COMMIT="$BUILD_COMMIT" -t "$registry-api:$BUILD_COMMIT" .
docker push "$registry-api:$BUILD_COMMIT"
docker build -t "$registry-traffic:$BUILD_COMMIT" load
docker push "$registry-traffic:$BUILD_COMMIT"
api_image=$(docker inspect --format '{{index .RepoDigests 0}}' "$registry-api:$BUILD_COMMIT")
traffic_image=$(docker inspect --format '{{index .RepoDigests 0}}' "$registry-traffic:$BUILD_COMMIT")
printf 'API_IMAGE=%s\nTRAFFIC_IMAGE=%s\nBUILD_COMMIT=%s\nPUBLIC_HOSTNAME=%s\n' "$api_image" "$traffic_image" "$BUILD_COMMIT" "$PUBLIC_HOSTNAME" > deploy/release.env
docker build -f deploy/Dockerfile.stack -t "$registry-stack:$BUILD_COMMIT" deploy
docker push "$registry-stack:$BUILD_COMMIT"
stack_image=$(docker inspect --format '{{index .RepoDigests 0}}' "$registry-stack:$BUILD_COMMIT")
# Check every package's actual visibility; do not assume a repository's privacy propagates.
export PACKAGE_REPOSITORY="$REPOSITORY"
python ci/private_packages.py
printf 'STACK_IMAGE=%s\n' "$stack_image" >> "$GITHUB_ENV"

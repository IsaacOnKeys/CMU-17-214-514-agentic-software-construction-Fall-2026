# Technical references checked during authoring

Reconstructed infrastructure choices are separate from the original CMU requirements. Recheck hosted-service permissions, regional prices and package security at the actual JIT trigger.

- [AWS Systems Manager Run Command](https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html): managed-instance deployment without inbound SSH.
- [GitHub private image publishing](https://docs.github.com/en/actions/tutorials/publish-packages/publish-docker-images): GHCR workflow conventions; verify actual package visibility separately.
- [Caddy automatic HTTPS](https://caddyserver.com/docs/automatic-https): hostname, public DNS and challenge reachability for the one-instance TLS gateway.
- [Compose 2.39.2 release checksums](https://github.com/docker/compose/releases/download/v2.39.2/checksums.txt): linux-x86_64 binary SHA256 `a55a8cd4ef103aac282812554e531aac8df7e914a287ee81e14d695556a22902`. The bootstrap pins that value; no resource has been provisioned.
- [Gitleaks releases](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1): the version required by the original brief, retained in the pipeline baseline.
- [GitHub advisory for vm2](https://github.com/advisories/GHSA-ch3r-j5x3-6q2m): nonexecuted critical-dependency probe context. Confirm the current npm audit verdict in a disposable probe directory before judging the hosted gate.

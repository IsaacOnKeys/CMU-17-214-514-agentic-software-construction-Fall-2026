# Your Better Slack workspace

Reconstructed blank scaffold. Copy this directory into a fresh private learner repository at HW2 release; copy core-api-v1.md, requirements.md, acceptance.md and templates you need from the package. Do not copy assessor/. Choose and implement your own server, frontend, Dockerfile, storage and unit tests.

Start with CAPABILITY.md and a validation harness. The harness must be independent of your server's implementation and run in its own container. The placeholder runner exits 2 until you write it. Set BASE_URL to the running server and CORE_ONLY=1 to skip capability checks. Exit 0 means every requested check passed; nonzero means failed or incomplete, with per-check core/capability output. Do not assume a reset endpoint or empty database. Finish within 300 seconds.

Keep decisions/, planning/ and transcripts/ with contemporaneous records; never commit secrets. Supply actual local/frontend/container/AWS run instructions and persistence volume settings when built.

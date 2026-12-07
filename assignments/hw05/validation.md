# HW05 authoring validation - 2026-12-07

Reconstructed material checks, not a passing learner submission.

- Durable notifier HTTP checks passed: idempotence/conflict, five-per-rolling-second quota, restart receipts, invalid payloads, and real error/latency/silent fault behavior.
- Independent DM/notification control accepted; its three broken notification variants produce wrong observable outcomes. A pending accepted DM survives app restart and delivers after service recovery.
- Short load-tool smoke passed against a synthetic single-upstream test server; output correctly marks the measurement ineligible for scaling acceptance. Comparator accepts valid synthetic nine-trial arithmetic and rejects short/ineligible input.
- `docker compose -f assignments/hw05/compose.starter.yaml config --no-interpolate --quiet`: passed.
- Actual 1/2/4-container routing, container-loss scenario, nine full scaling trials, student notification policy and old client/frontend: NOT RUN. Docker CLI/Compose exist but the local Docker daemon did not answer the bounded availability investigation. No scaling/runtime claim is made.

Course integration recheck passed: 198 queue rows, 107 JIT prompts, 110 workbook local links and 190 course-level Markdown links; five cloud teardown pairs retained. All 14 original source repository SHAs and 751 tracked source-file hashes remain unchanged. The workbook was read only; existing learner statuses/progress and unrelated local edits were preserved.

Authoring validation is separate from learner readiness/completion and official assessment. No future contract was released into a learner repository, no student solution was submitted, no cloud resources or hosted CI runs were created, and no real >=3.5-hour operating block was claimed. Checkpoint-specific capability/policy controls and Jenkins mutations must be selected against the learner's own frozen choices at those checkpoints.

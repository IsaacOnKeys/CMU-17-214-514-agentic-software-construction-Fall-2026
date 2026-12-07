# HW06 requirements and traceability

Version 1.0.0 - reconstructed package. Published deliverables and constraints remain authoritative in [the original brief](source/official-brief.md); its calendar dates become ordered checkpoints for self-paced study.

| Requirement | Source | Label | Public obligation | Verification |
|---|---|---|---|---|
| H6-PROCESS | Brief: deliverables / process / agent use | Adapted | Keep actual plans, raw transcripts, immutable final/checkpoint commits and contemporaneous decisions; never fabricate evidence | Git history and artifact review using rubric.md |
| H6-CORE | Brief: system / functionality | Reconstructed substitute for private inputs | Satisfy the local contract(s) and externally visible behavior at this release | Independent HTTP/behavior tests plus required live demonstration |
| H6-VERIFY | Brief: verification | Adapted | Test the system and assess test quality against independent behavior controls | assessor/README.md and item-level rubric |
| H6-DESIGN | Brief: design / memory | Original objective, reconstructed guidance | Defend specified tradeoffs, scope and accurate decision records | Code inspection, counterexamples and rubric |
| H6-RELEASE | Project freeze policy | Adapted | Freeze source, core, rubric and evaluator before implementation; freeze learner policy at checkpoint | tools/release.py with hashes and immutable commit |

1. Continue the accepted HW5 v3 app. Read deploy/README.md and operations/README.md; no new API version. Write pipeline, observability and degradation ADRs before affected work. Use the scaffold, not the assessor's fault schedule.
2. Adapt the supplied one-instance AWS baseline to your actual services and persistence. Configure secrets outside Git/images/chat/logs. Check identity, region, account, budget and resource ledger before requesting provisioning approval. Checkpoint: real deployment health, pipeline tests/static gate/published private stack, observability ADR <=300 words. Capture and tear down idle checkpoint resources.
3. Finish the pipeline: PR/main tests, static gate, dependency audit and gitleaks 8.30.1; private image/stack publishing; main-only deploy; exact-commit deployed-health wait; dependency cache; cancellation; job timeouts; docs-only skip. Test rejection of a synthetic secret and a known-critical dependency in isolated branches.
4. Instrument structured events tying each accepted DM and notification attempt to request/message/user IDs; collect a useful metric and test an alert on visible user harm. Never log the keyed NOTIFY_URL. An independent operator deploys the separate service and keeps timing/records private.
5. Freeze load/traffic.mjs and run it unmodified in your deployed stack during one REAL contiguous >=3.5-hour operating block. Register start/end with the operator; monitoring must acknowledge at least one degradation using evidence. Deployed commits must have complete green pipeline and exact-commit health evidence. Messages remain correct while the notifier is unavailable.
6. Capture raw telemetry, traffic logs and pipeline/deploy history BEFORE teardown. Write OPERATIONS.md <=400 incident words excluding quoted telemetry: timeline, localization, impact and one DM trace from your own records; include checkpoint/rotation evidence separately. Compare against independent service records. Teardown must be executed and ledger reconciled; there is no HW6 oral defense.

Detailed observable HTTP obligations are numbered by method/path in the contract documents. Every evaluator check records its contract route/requirement. Every original scoring item has a stable H6-Gxx ID in rubric.md. Record deviations explicitly before release; if a lawful private original is available, choose one coherent contract set and corresponding controls, never mix incompatible specifications.

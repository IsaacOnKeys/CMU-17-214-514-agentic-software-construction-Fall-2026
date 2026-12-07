# HW02: Better Slack

Reconstructed self-study exercise package, version 1.0.0. [Original CMU brief](source/official-brief.md) | [Provenance](source/README.md) | [Simple explanations](explanations.md) | [Requirements](requirements.md) | [Acceptance](acceptance.md).

Read this package only at its release row in the Excel queue. Authoring materials in advance does not complete the learner task, freeze a learner's choices, or provision infrastructure. Copy only learner files into the working repository; `assessor/` contains spoilers and must stay with an independent reviewer. A directory label is not access control. Use separate repositories/accounts for genuine separation.

1. At JIT-014 read core-api-v1.md, requirements.md and acceptance.md; freeze their hashes with tools/release.py. Start a fresh private application repository from workspace/ (there is deliberately no server implementation).
2. Read explanations.md. Specify unseen messages and recent activity precisely in CAPABILITY.md using the supplied questions. Write your own black-box harness before the server. It must build from harness/Dockerfile, read BASE_URL, support CORE_ONLY=1, report core/capability checks separately, use unique data and finish within 5 minutes.
3. Checkpoint: have an independent reviewer challenge ambiguous inputs, outputs, ordering, persistence and errors. Freeze CAPABILITY.md and capability-replay.json before the main build. This stricter freeze is a self-study adaptation.
4. Build server and frontend, unit tests and container; choose your own language/storage. Write four founding ADRs (data model with diagram, capability designs, storage, stack) with their actual changes. Do not copy the assessor control server.
5. Use the independent conforming/nonconforming controls to judge the harness. Run your own system tests, public API checks and browser demonstration. Plan one bounded AWS demonstration with cost/identity checks and teardown; HW6 supplies a later operational baseline, not a replacement for your HW2 deployment work.
6. Save exact final commit, evidence, plans, transcripts and ADRs. Demonstrate local/container/frontend/AWS run instructions. Tear down the demonstration resources. Explain one decision unassisted.

Use [tools/release.py](tools/release.py) to freeze current package and assessment hashes at the JIT release, then a checkpoint snapshot after learner choices are reviewed. Keep future releases out of the learner repository. `LOCATION.md` records the actual private repository, baseline commit and evidence. Record pass, fail, blocked and unassessed separately. A reconstructed test pass is not an official CMU grade.

All assignment-specific instructions, templates, scripts and controls live under this folder. [Saved operational prompts](prompts/INDEX.md) and [rubric](rubric.md) are local; existing course-level links are retained as navigation into this folder.

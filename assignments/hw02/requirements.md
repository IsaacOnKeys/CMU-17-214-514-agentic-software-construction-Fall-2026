# HW02 requirements and traceability

Version 1.0.0 - reconstructed package. Published deliverables and constraints remain authoritative in [the original brief](source/official-brief.md); its calendar dates become ordered checkpoints for self-paced study.

| Requirement | Source | Label | Public obligation | Verification |
|---|---|---|---|---|
| H2-PROCESS | Brief: deliverables / process / agent use | Adapted | Keep actual plans, raw transcripts, immutable final/checkpoint commits and contemporaneous decisions; never fabricate evidence | Git history and artifact review using rubric.md |
| H2-CORE | Brief: system / functionality | Reconstructed substitute for private inputs | Satisfy the local contract(s) and externally visible behavior at this release | Independent HTTP/behavior tests plus required live demonstration |
| H2-VERIFY | Brief: verification | Adapted | Test the system and assess test quality against independent behavior controls | assessor/README.md and item-level rubric |
| H2-DESIGN | Brief: design / memory | Original objective, reconstructed guidance | Defend specified tradeoffs, scope and accurate decision records | Code inspection, counterexamples and rubric |
| H2-RELEASE | Project freeze policy | Adapted | Freeze source, core, rubric and evaluator before implementation; freeze learner policy at checkpoint | tools/release.py with hashes and immutable commit |

1. At JIT-014 read core-api-v1.md, requirements.md and acceptance.md; freeze their hashes with tools/release.py. Start a fresh private application repository from workspace/ (there is deliberately no server implementation).
2. Read explanations.md. Specify unseen messages and recent activity precisely in CAPABILITY.md using the supplied questions. Write your own black-box harness before the server. It must build from harness/Dockerfile, read BASE_URL, support CORE_ONLY=1, report core/capability checks separately, use unique data and finish within 5 minutes.
3. Checkpoint: have an independent reviewer challenge ambiguous inputs, outputs, ordering, persistence and errors. Freeze CAPABILITY.md and capability-replay.json before the main build. This stricter freeze is a self-study adaptation.
4. Build server and frontend, unit tests and container; choose your own language/storage. Write four founding ADRs (data model with diagram, capability designs, storage, stack) with their actual changes. Do not copy the assessor control server.
5. Use the independent conforming/nonconforming controls to judge the harness. Run your own system tests, public API checks and browser demonstration. Plan one bounded AWS demonstration with cost/identity checks and teardown; HW6 supplies a later operational baseline, not a replacement for your HW2 deployment work.
6. Save exact final commit, evidence, plans, transcripts and ADRs. Demonstrate local/container/frontend/AWS run instructions. Tear down the demonstration resources. Explain one decision unassisted.

Detailed observable HTTP obligations are numbered by method/path in the contract documents. Every evaluator check records its contract route/requirement. Every original scoring item has a stable H2-Gxx ID in rubric.md. Record deviations explicitly before release; if a lawful private original is available, choose one coherent contract set and corresponding controls, never mix incompatible specifications.

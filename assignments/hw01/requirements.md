# HW01 requirements and traceability

Version 1.0.0 - reconstructed package. Published deliverables and constraints remain authoritative in [the original brief](source/official-brief.md); its calendar dates become ordered checkpoints for self-paced study.

| Requirement | Source | Label | Public obligation | Verification |
|---|---|---|---|---|
| H1-PROCESS | Brief: deliverables / process / agent use | Adapted | Keep actual plans, raw transcripts, immutable final/checkpoint commits and contemporaneous decisions; never fabricate evidence | Git history and artifact review using rubric.md |
| H1-CORE | Brief: system / functionality | Reconstructed substitute for private inputs | Satisfy the local contract(s) and externally visible behavior at this release | Independent HTTP/behavior tests plus required live demonstration |
| H1-VERIFY | Brief: verification | Adapted | Test the system and assess test quality against independent behavior controls | assessor/README.md and item-level rubric |
| H1-DESIGN | Brief: design / memory | Original objective, reconstructed guidance | Defend specified tradeoffs, scope and accurate decision records | Code inspection, counterexamples and rubric |
| H1-RELEASE | Project freeze policy | Adapted | Freeze source, core, rubric and evaluator before implementation; freeze learner policy at checkpoint | tools/release.py with hashes and immutable commit |

1. Copy `starter/` into a new private working repository; do not copy assessor/. Run `npm ci`, `npm run check`, `npm test`, `npm run dev`. Open two browser profiles. The skipped property is unfinished learner work, not a passed check.
2. Read the six claims in starter/README.md. Audit each before making broad repairs: interpretation, observed result, reproducible evidence, severity. Do not open the assessor's defect inventory.
3. After the testing lecture/lab, diagnose testing friction. Write your plan with bounded agent tasks and verification checkpoints.
4. Commit a scoped testability refactor with existing tests green immediately before and after. Keep this diff separate from behavior repairs.
5. Add claim-derived tests and a meaningful fast-check property with a scope comment. Repair the system; map fixes and regressions to each claim. Exercise browser reload, restart, switching channels and connection recovery as well as HTTP.
6. Save audit, repairs, adequacy note, plan, 5-10 real supervision decisions, reflection, tool/model disclosure and exported transcripts. Complete the independent acceptance review and an unassisted decision conversation.

Detailed observable HTTP obligations are numbered by method/path in the contract documents. Every evaluator check records its contract route/requirement. Every original scoring item has a stable H1-Gxx ID in rubric.md. Record deviations explicitly before release; if a lawful private original is available, choose one coherent contract set and corresponding controls, never mix incompatible specifications.

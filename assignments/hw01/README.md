# HW01: Bad Slack

Reconstructed self-study exercise package, version 1.0.0. [Original CMU brief](source/official-brief.md) | [Provenance](source/README.md) | [Simple explanations](explanations.md) | [Requirements](requirements.md) | [Acceptance](acceptance.md).

Read this package only at its release row in the Excel queue. Authoring materials in advance does not complete the learner task, freeze a learner's choices, or provision infrastructure. Copy only learner files into the working repository; `assessor/` contains spoilers and must stay with an independent reviewer. A directory label is not access control. Use separate repositories/accounts for genuine separation.

1. Copy `starter/` into a new private working repository; do not copy assessor/. Run `npm ci`, `npm run check`, `npm test`, `npm run dev`. Open two browser profiles. The skipped property is unfinished learner work, not a passed check.
2. Read the six claims in starter/README.md. Audit each before making broad repairs: interpretation, observed result, reproducible evidence, severity. Do not open the assessor's defect inventory.
3. After the testing lecture/lab, diagnose testing friction. Write your plan with bounded agent tasks and verification checkpoints.
4. Commit a scoped testability refactor with existing tests green immediately before and after. Keep this diff separate from behavior repairs.
5. Add claim-derived tests and a meaningful fast-check property with a scope comment. Repair the system; map fixes and regressions to each claim. Exercise browser reload, restart, switching channels and connection recovery as well as HTTP.
6. Save audit, repairs, adequacy note, plan, 5-10 real supervision decisions, reflection, tool/model disclosure and exported transcripts. Complete the independent acceptance review and an unassisted decision conversation.

Use [tools/release.py](tools/release.py) to freeze current package and assessment hashes at the JIT release, then a checkpoint snapshot after learner choices are reviewed. Keep future releases out of the learner repository. `LOCATION.md` records the actual private repository, baseline commit and evidence. Record pass, fail, blocked and unassessed separately. A reconstructed test pass is not an official CMU grade.

All assignment-specific instructions, templates, scripts and controls live under this folder. [Saved operational prompts](prompts/INDEX.md) and [rubric](rubric.md) are local; existing course-level links are retained as navigation into this folder.

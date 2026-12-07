# HW04: Jenkins

Reconstructed self-study exercise package, version 1.0.0. [Original CMU brief](source/official-brief.md) | [Provenance](source/README.md) | [Simple explanations](explanations.md) | [Requirements](requirements.md) | [Acceptance](acceptance.md).

Read this package only at its release row in the Excel queue. Authoring materials in advance does not complete the learner task, freeze a learner's choices, or provision infrastructure. Copy only learner files into the working repository; `assessor/` contains spoilers and must stay with an independent reviewer. A directory label is not access control. Use separate repositories/accounts for genuine separation.

1. Read source/README.md. The required upstream commit is recorded in source/snapshot.json. Use the full-history upstream/jenkins archive read-only; tools/prepare.py creates a separate local worktree/repository with tracked course scaffolds and hw4-start. Do not shallow-clone or substitute another Jenkins version.
2. Install JDK 21 (25 permitted) and Maven only when HW4 is reached. Run the exact build/core/functional commands in setup.md. Record baseline failures rather than silently updating dependencies or source.
3. Read across Jenkins to trace four archaeology decisions. Find two historical written records and write two evidence-based reconstructed records. Each section <=250 words; cite snapshot lines and document revisions as of the brief's historical cutoff, disclose unknown rationale.
4. Choose ONE structural refactor inside the XML persistence allowlist. Write PROPOSAL.md <=500 words with two rejected alternatives, external callers and code evidence. Commit it before refactoring.
5. Write new characterization test classes and fixtures first, with concrete pinned/unpinned lists. Run on the original code, commit, then refactor in small green steps. Preserve pre-existing bugs, public/protected APIs, extension points and ConverterImpl naming.
6. Use tools/evaluate.py to build a clean evaluation copy containing only permitted source changes and new allowed test files. Run both required suites, behavior-preservation checks and independent test controls. Do not edit existing tests or rely on changes outside the allowlist. Save history, planning and transcripts; explain subsystem behavior unassisted.

Use [tools/release.py](tools/release.py) to freeze current package and assessment hashes at the JIT release, then a checkpoint snapshot after learner choices are reviewed. Keep future releases out of the learner repository. `LOCATION.md` records the actual private repository, baseline commit and evidence. Record pass, fail, blocked and unassessed separately. A reconstructed test pass is not an official CMU grade.

All assignment-specific instructions, templates, scripts and controls live under this folder. [Saved operational prompts](prompts/INDEX.md) and [rubric](rubric.md) are local; existing course-level links are retained as navigation into this folder.

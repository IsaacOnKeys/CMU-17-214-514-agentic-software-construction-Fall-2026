# HW04 requirements and traceability

Version 1.0.0 - reconstructed package. Published deliverables and constraints remain authoritative in [the original brief](source/official-brief.md); its calendar dates become ordered checkpoints for self-paced study.

| Requirement | Source | Label | Public obligation | Verification |
|---|---|---|---|---|
| H4-PROCESS | Brief: deliverables / process / agent use | Adapted | Keep actual plans, raw transcripts, immutable final/checkpoint commits and contemporaneous decisions; never fabricate evidence | Git history and artifact review using rubric.md |
| H4-CORE | Brief: system / functionality | Reconstructed substitute for private inputs | Preserve the exact snapshot behavior and subsystem interfaces within the published allowlist | Clean-tree core/functional suites, private characterization and code review |
| H4-VERIFY | Brief: verification | Adapted | Test the system and assess test quality against independent behavior controls | assessor/README.md and item-level rubric |
| H4-DESIGN | Brief: design / memory | Original objective, reconstructed guidance | Defend specified tradeoffs, scope and accurate decision records | Code inspection, counterexamples and rubric |
| H4-RELEASE | Project freeze policy | Adapted | Freeze source, core, rubric and evaluator before implementation; freeze learner policy at checkpoint | tools/release.py with hashes and immutable commit |

1. Read source/README.md. The required upstream commit is recorded in source/snapshot.json. Use the full-history upstream/jenkins archive read-only; tools/prepare.py creates a separate local worktree/repository with tracked course scaffolds and hw4-start. Do not shallow-clone or substitute another Jenkins version.
2. Install JDK 21 (25 permitted) and Maven only when HW4 is reached. Run the exact build/core/functional commands in setup.md. Record baseline failures rather than silently updating dependencies or source.
3. Read across Jenkins to trace four archaeology decisions. Find two historical written records and write two evidence-based reconstructed records. Each section <=250 words; cite snapshot lines and document revisions as of the brief's historical cutoff, disclose unknown rationale.
4. Choose ONE structural refactor inside the XML persistence allowlist. Write PROPOSAL.md <=500 words with two rejected alternatives, external callers and code evidence. Commit it before refactoring.
5. Write new characterization test classes and fixtures first, with concrete pinned/unpinned lists. Run on the original code, commit, then refactor in small green steps. Preserve pre-existing bugs, public/protected APIs, extension points and ConverterImpl naming.
6. Use tools/evaluate.py to build a clean evaluation copy containing only permitted source changes and new allowed test files. Run both required suites, behavior-preservation checks and independent test controls. Do not edit existing tests or rely on changes outside the allowlist. Save history, planning and transcripts; explain subsystem behavior unassisted.

The exact allowed subsystem and behavior-preservation obligations are in the original brief and setup.md. The clean evaluator records copied/ignored paths and each suite result. Every original scoring item has a stable H4-Gxx ID in rubric.md. Record deviations explicitly before release; if a lawful private original is available, choose one coherent contract set and corresponding controls, never mix incompatible specifications.

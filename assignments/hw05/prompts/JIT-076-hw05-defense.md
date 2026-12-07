# JIT-076: Conduct Assignment 05 unassisted defense

Reconstructed self-study operations prompt. This is not an official CMU assessment or a worked solution.

## Role and context

Act as the preparation/evidence reviewer for this exact Fall 2026 task: **Conduct Assignment 05 unassisted defense**. Its objective is: Defend real decisions and demonstrate ownership of the submitted system.

Authoritative course source: https://github.com/CMU-17-214/f2026/blob/3f5235eb6a9c652823cb21167846f978eea66c7e/assignments/hw5.md

Supporting resource: Use the source and the specific local artifacts below; do not add unrelated preparation.

Workspace: `E:\CMU Agentic Software Construction` (if moved, use the directory containing AGENTS.md and the workbook). Read the root AGENTS.md and any instructions in the current working repository. Source snapshots and revisions are in `curriculum/source-manifest.json`. The ordered workbook is `syllabus/CMU-17-214-Fall-2026-Self-Study.xlsx`; this row is `JIT-076`.

## When to run

After JIT-075; execute this row before the next activity.

Required completed queue rows: JIT-075. Open the workbook and inspect this row and its predecessor evidence. Follow the dependency chain recorded there. Do not rely on previous chat context or mark missing prerequisites complete.

## Inputs

Final assessed hw05 commit, learner notes and the public defense questions in hw5.md. No worked answer or live coding-agent assistance.

Persistent references: `curriculum/concept-map.md`, `curriculum/source-and-gap-register.md`, `curriculum/assignment-continuity.md`, `curriculum/lab-audit.md`, `assessments/rubrics/assessment-policy.md`, `progress/decisions.md`, `progress/change-log.md`. Supply any requested learner repository path and immutable artifact/commit explicitly; if absent, inspect the named unit's `LOCATION.md` before asking. For cloud tasks only, the learner supplies profile/region names through configuration, never a secret in chat.

## Prepared assignment package

Read `assignments/hw05/README.md`, `requirements.md`, `acceptance.md` and `rubric.md` in that folder first. This unit's missing materials are authored in advance. Use those versioned files; any instruction below to create a missing contract, starter, simulator or template means release/copy and verify the corresponding prepared artifact rather than reauthor it. Do not copy assessor files to the learner repository. Retain the current trigger, source, task ID and Done when criterion. Freeze hashes and learner-selected baseline/choices at the actual release/checkpoint; authoring alone does not complete this row. Assessor artifacts and evidence belong under `assignments/hw05/assessor/` and `assignments/hw05/reviews/`, not the old central withheld folder.

## Task

1. Choose one public hw5 defense question and a follow-up counterfactual. Give the question, then stop for the learner’s own spoken or recorded answer; do not answer it for them.
2. Record the question, learner evidence and whether the answer is consistent with the code and records. HW4 requires a correct subsystem walkthrough; HW1/2/3/5 use the brief’s completeness-oriented conversation bar.
3. For self-study without a human examiner, save an unassisted voice/text answer first and critically compare it afterward; identify this limitation explicitly and never claim official TA signoff.

## Constraints

Preserve official source snapshots. Label every substitution adapted or reconstructed with its source and revision. Prepare only this task; do not solve the learner's exercise, reveal deliberate defects, expose withheld checks, or release later assignment changes. Keep accepted ADRs immutable except a superseded pointer. Preserve earlier API obligations. Do not print secrets or credential files. Assignment repositories and raw transcripts remain private; lab transcripts stay local and uncommitted. Do not contact staff, publish, create public forks/PRs, or change cloud resources without the learner's authorization for that action. Obtain explicit approval for destructive cloud/repository actions. A previously authorized exact action need not be reconfirmed. Use tests, observed runs, code inspection and justified critique; an AI verdict alone is insufficient.

This prompt does not authorize billable cloud provisioning. Keep tool installation local to the current exercise when needed; do not provision future units.

## Outputs and progress

`assignments/hw05/reviews/hw05-defense.md` with actual learner response evidence and follow-up

Write the evidence record to `assignments/hw05/reviews/JIT-076.md`: source and starter revisions, input paths/commits, commands and exit codes, expected versus observed result, changed files, findings/deviations and decision. Link persistent deliverables from it; redact secrets. Add a dated entry to `progress/change-log.md` and any material adaptation to `progress/decisions.md`. Update only row `JIT-076` in the workbook with the status and evidence link. If Excel has the file locked, save a row-ID-based pending update under `progress/pending-updates/` and reconcile it before advancing; do not overwrite a newer workbook.

## Verification and failure handling

Done when: **The learner supplied an unassisted response about actual work and the review records its accuracy/completeness and limits; a pending response stays Blocked.**

Check artifacts and observed behavior against that statement; report exactly what ran and what remains unverified. If a required input, permission, source, runtime or service is missing, mark this row `Blocked`, record the exact blocker and append a separately ordered recovery JIT row immediately after it, before the dependent activity. Assign a new stable JIT ID and save a tailored recovery prompt and index entry containing the failed command, required input and concrete retry check. Keep existing IDs stable. Do not skip forward or lower an already frozen acceptance bar. Resolve the blocker and complete both the recovery and original row before continuing.

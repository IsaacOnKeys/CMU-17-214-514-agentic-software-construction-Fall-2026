# HW03: Two Roads

Reconstructed self-study exercise package, version 1.0.0. [Original CMU brief](source/official-brief.md) | [Provenance](source/README.md) | [Simple explanations](explanations.md) | [Requirements](requirements.md) | [Acceptance](acceptance.md).

Read this package only at its release row in the Excel queue. Authoring materials in advance does not complete the learner task, freeze a learner's choices, or provision infrastructure. Copy only learner files into the working repository; `assessor/` contains spoilers and must stay with an independent reviewer. A directory label is not access control. Use separate repositories/accounts for genuine separation.

1. Snapshot the accepted HW2 commit, frozen v1 contract, CAPABILITY.md, old capability scenarios and decision history. Continue in that same repository.
2. Release core-api-v2.md; run tools/build_v1_client.py with the frozen HW2 capability replay. The assessor retains a separate copy and hashes of the resulting ta-client/. Do not edit that client to accommodate new code.
3. Before implementation write AUDIT.md: one impact sentence and up to five code locations per new feature; exactly two contextual smells with checkpoint file/line evidence; compatibility discussion <=250 words; evolve/regenerate decision <=100 words.
4. Update and freeze capability decisions for tombstones, recent activity and visible channels. Preserve all prior core defaults and the old client's basic functionality.
5. Evolve the implementation, or regenerate server internals without copying old server code. Preserve harness, frontend, plans and append-only ADR history in either case. Extend tests/harness to old and new behavior.
6. Run the immutable v1 client, independent v1/v2 checks, harness controls and frontend. Append <=5 sentences to checkpoint AUDIT.md without rewriting it. Update data-model and one ADR per capability; account for every touched HW2 decision. Save evidence and defend a compatibility choice.

Use [tools/release.py](tools/release.py) to freeze current package and assessment hashes at the JIT release, then a checkpoint snapshot after learner choices are reviewed. Keep future releases out of the learner repository. `LOCATION.md` records the actual private repository, baseline commit and evidence. Record pass, fail, blocked and unassessed separately. A reconstructed test pass is not an official CMU grade.

All assignment-specific instructions, templates, scripts and controls live under this folder. [Saved operational prompts](prompts/INDEX.md) and [rubric](rubric.md) are local; existing course-level links are retained as navigation into this folder.

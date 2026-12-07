# HW03 requirements and traceability

Version 1.0.0 - reconstructed package. Published deliverables and constraints remain authoritative in [the original brief](source/official-brief.md); its calendar dates become ordered checkpoints for self-paced study.

| Requirement | Source | Label | Public obligation | Verification |
|---|---|---|---|---|
| H3-PROCESS | Brief: deliverables / process / agent use | Adapted | Keep actual plans, raw transcripts, immutable final/checkpoint commits and contemporaneous decisions; never fabricate evidence | Git history and artifact review using rubric.md |
| H3-CORE | Brief: system / functionality | Reconstructed substitute for private inputs | Satisfy the local contract(s) and externally visible behavior at this release | Independent HTTP/behavior tests plus required live demonstration |
| H3-VERIFY | Brief: verification | Adapted | Test the system and assess test quality against independent behavior controls | assessor/README.md and item-level rubric |
| H3-DESIGN | Brief: design / memory | Original objective, reconstructed guidance | Defend specified tradeoffs, scope and accurate decision records | Code inspection, counterexamples and rubric |
| H3-RELEASE | Project freeze policy | Adapted | Freeze source, core, rubric and evaluator before implementation; freeze learner policy at checkpoint | tools/release.py with hashes and immutable commit |

1. Snapshot the accepted HW2 commit, frozen v1 contract, CAPABILITY.md, old capability scenarios and decision history. Continue in that same repository.
2. Release core-api-v2.md; run tools/build_v1_client.py with the frozen HW2 capability replay. The assessor retains a separate copy and hashes of the resulting ta-client/. Do not edit that client to accommodate new code.
3. Before implementation write AUDIT.md: one impact sentence and up to five code locations per new feature; exactly two contextual smells with checkpoint file/line evidence; compatibility discussion <=250 words; evolve/regenerate decision <=100 words.
4. Update and freeze capability decisions for tombstones, recent activity and visible channels. Preserve all prior core defaults and the old client's basic functionality.
5. Evolve the implementation, or regenerate server internals without copying old server code. Preserve harness, frontend, plans and append-only ADR history in either case. Extend tests/harness to old and new behavior.
6. Run the immutable v1 client, independent v1/v2 checks, harness controls and frontend. Append <=5 sentences to checkpoint AUDIT.md without rewriting it. Update data-model and one ADR per capability; account for every touched HW2 decision. Save evidence and defend a compatibility choice.

Detailed observable HTTP obligations are numbered by method/path in the contract documents. Every evaluator check records its contract route/requirement. Every original scoring item has a stable H3-Gxx ID in rubric.md. Record deviations explicitly before release; if a lawful private original is available, choose one coherent contract set and corresponding controls, never mix incompatible specifications.

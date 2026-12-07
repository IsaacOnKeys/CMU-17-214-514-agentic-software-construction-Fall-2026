# HW05: Scale What You Built

Reconstructed self-study exercise package, version 1.0.0. [Original CMU brief](source/official-brief.md) | [Provenance](source/README.md) | [Simple explanations](explanations.md) | [Requirements](requirements.md) | [Acceptance](acceptance.md).

Read this package only at its release row in the Excel queue. Authoring materials in advance does not complete the learner task, freeze a learner's choices, or provision infrastructure. Copy only learner files into the working repository; `assessor/` contains spoilers and must stay with an independent reviewer. A directory label is not access control. Use separate repositories/accounts for genuine separation.

1. Continue the accepted HW3 app. Carry frozen v1/v2 contracts, old capability client, frontend, harness and decisions. Copy compose.starter.yaml to compose.yaml, adapt only app build/dependencies/configuration, retain api/proxy service names and the supplied proxy headers.
2. Run the local notifier and proxy; scale api to 1-4. Release core-api-v3.md. Record each examined guarantee and its code location in SCALE-AUDIT.md. For each at-risk guarantee, write a one-command check and preserve evidence that it fails at the checkpoint.
3. Run the fixed load measurement at one replica. Draft NOTIFICATIONS.md, then review and freeze its policy before implementing notification behavior.
4. Make the same application correct under replicas and replica loss. Implement your chosen notification architecture. Do not change public contracts, the supplied load or the service's quota to fit the implementation.
5. Extend your harness to v3 and your policy, using BASE_URL, CORE_ONLY and NOTIFY_URL. Exercise bursts across replicas and retained independent service records. Run 1/2/4 scaling using the fixed repeat protocol; keep raw results and X-Upstream evidence.
6. Explain what changed in every at-risk audit row; preserve the checkpoint. Supersede invalid ADRs and record notification transport, quota, deduplication and pending-work recovery with rejected alternatives. Recheck old client/frontend and unit tests. No AWS deployment in HW5. Save evidence and explain one audit or policy choice unassisted.

Use [tools/release.py](tools/release.py) to freeze current package and assessment hashes at the JIT release, then a checkpoint snapshot after learner choices are reviewed. Keep future releases out of the learner repository. `LOCATION.md` records the actual private repository, baseline commit and evidence. Record pass, fail, blocked and unassessed separately. A reconstructed test pass is not an official CMU grade.

All assignment-specific instructions, templates, scripts and controls live under this folder. [Saved operational prompts](prompts/INDEX.md) and [rubric](rubric.md) are local; existing course-level links are retained as navigation into this folder.

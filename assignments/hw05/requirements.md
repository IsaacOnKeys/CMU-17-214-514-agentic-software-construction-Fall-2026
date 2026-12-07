# HW05 requirements and traceability

Version 1.0.0 - reconstructed package. Published deliverables and constraints remain authoritative in [the original brief](source/official-brief.md); its calendar dates become ordered checkpoints for self-paced study.

| Requirement | Source | Label | Public obligation | Verification |
|---|---|---|---|---|
| H5-PROCESS | Brief: deliverables / process / agent use | Adapted | Keep actual plans, raw transcripts, immutable final/checkpoint commits and contemporaneous decisions; never fabricate evidence | Git history and artifact review using rubric.md |
| H5-CORE | Brief: system / functionality | Reconstructed substitute for private inputs | Satisfy the local contract(s) and externally visible behavior at this release | Independent HTTP/behavior tests plus required live demonstration |
| H5-VERIFY | Brief: verification | Adapted | Test the system and assess test quality against independent behavior controls | assessor/README.md and item-level rubric |
| H5-DESIGN | Brief: design / memory | Original objective, reconstructed guidance | Defend specified tradeoffs, scope and accurate decision records | Code inspection, counterexamples and rubric |
| H5-RELEASE | Project freeze policy | Adapted | Freeze source, core, rubric and evaluator before implementation; freeze learner policy at checkpoint | tools/release.py with hashes and immutable commit |

1. Continue the accepted HW3 app. Carry frozen v1/v2 contracts, old capability client, frontend, harness and decisions. Copy compose.starter.yaml to compose.yaml, adapt only app build/dependencies/configuration, retain api/proxy service names and the supplied proxy headers.
2. Run the local notifier and proxy; scale api to 1-4. Release core-api-v3.md. Record each examined guarantee and its code location in SCALE-AUDIT.md. For each at-risk guarantee, write a one-command check and preserve evidence that it fails at the checkpoint.
3. Run the fixed load measurement at one replica. Draft NOTIFICATIONS.md, then review and freeze its policy before implementing notification behavior.
4. Make the same application correct under replicas and replica loss. Implement your chosen notification architecture. Do not change public contracts, the supplied load or the service's quota to fit the implementation.
5. Extend your harness to v3 and your policy, using BASE_URL, CORE_ONLY and NOTIFY_URL. Exercise bursts across replicas and retained independent service records. Run 1/2/4 scaling using the fixed repeat protocol; keep raw results and X-Upstream evidence.
6. Explain what changed in every at-risk audit row; preserve the checkpoint. Supersede invalid ADRs and record notification transport, quota, deduplication and pending-work recovery with rejected alternatives. Recheck old client/frontend and unit tests. No AWS deployment in HW5. Save evidence and explain one audit or policy choice unassisted.

Detailed observable HTTP obligations are numbered by method/path in the contract documents. Every evaluator check records its contract route/requirement. Every original scoring item has a stable H5-Gxx ID in rubric.md. Record deviations explicitly before release; if a lawful private original is available, choose one coherent contract set and corresponding controls, never mix incompatible specifications.

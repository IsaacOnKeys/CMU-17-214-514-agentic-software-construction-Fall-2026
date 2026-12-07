# HW3 independent assessment

The wrappers here reuse the earlier private HTTP oracle and activate v2. Start `python assignments/hw03/assessor/control_server.py --port 3901 --db <private-db>`; run `python assignments/hw03/assessor/check_api.py --base http://127.0.0.1:3901`. The correct target must pass. assess_harness.py adds private-channel visibility and hard-delete controls to the earlier core matrix; run with the same arguments as HW2. Keep controls private and retain calibration evidence.

Build the v1 client from frozen HW2 capability scenarios with tools/build_v1_client.py, validate on the accepted HW2 baseline, then retain it separately and hash it. Run the exact client on the final HW3 commit without changing its code or scenarios. Review v1 defaults, v2 deletion/kinds, restart, capability tombstone/visibility decisions, harness quality, frontend and carried data. Capability-specific controls still require the student's frozen specification.

Verify checkpoint AUDIT.md was preserved, the final addendum is <=5 sentences, and evolve/regenerate history matches the claim. In regeneration, reject copied old server code while preserving frontend/harness/ADRs/planning. Apply the local full rubric. No new requirement may be invented after seeing the solution.

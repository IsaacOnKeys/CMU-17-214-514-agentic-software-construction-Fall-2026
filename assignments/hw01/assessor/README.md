# HW1 assessor procedure

Keep this folder private. Read defect-registry.md only as assessor. Boot the learner's submitted app following its README, then run `python assignments/hw01/assessor/check_http.py --base http://127.0.0.1:3001` from the course root. The supplied starter should fail claim-derived checks; a repaired system should pass. Preserve bug-report output without handing over the test source.

Independently verify sessions and messages over a real stop/restart using the same data file and old token. Inspect two browser profiles: membership, switching channels, two readers' unread state, open-to-mark-read, reload, live delivery, dropped/restored connection, safe text. Use a disconnected interval longer than one message and compare the latest-50 view to HTTP history; no duplicate IDs or wrong-channel messages.

Review adequacy and at least one meaningful fast-check invariant; it must exercise the app and explain what it misses. Check separate behavior-preserving refactor commits with green tests before/after, then repair commits and claim mapping. Apply rubric.md item by item; preserve failures, blocked runs and human-review evidence. These HTTP checks are a subset, never proof that every browser or socket claim holds.

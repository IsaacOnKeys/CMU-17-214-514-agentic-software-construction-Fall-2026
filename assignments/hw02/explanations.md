# HW02: simple explanations

Reconstructed teaching notes; read alongside the original brief, not as an official CMU text.

A contract describes externally observable behavior: send this request under these conditions and receive this response and state change. It does not choose your internal architecture.

A validation harness acts like an unfamiliar client. It should accept another correct implementation and reject observable violations. Tests that inspect your database tables or assume it starts empty are not portable contract tests.

A capability specification fills a deliberately open design choice. Specify the boundary cases, not just the happy path. An ADR explains why you chose that design and rejected alternatives; the specification says what a client can rely on.

Deterministic verdicts do not require hardcoded IDs. Generate unique test namespaces, derive IDs from responses and assert ordering/invariants. Keep core and capability results separate so a capability disagreement cannot hide a core defect.

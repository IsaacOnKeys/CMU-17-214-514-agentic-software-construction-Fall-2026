# Reconstructed ADR examples (unrelated system)

Weak: "We use PostgreSQL because it is good." It lacks context, alternatives and consequences.

Useful: "Our booking service must not confirm two reservations for one seat. We choose a database uniqueness constraint and transactions rather than an in-process lock because more than one process writes. This adds migration/connection management costs. We reject a process-local map because it cannot enforce uniqueness across workers. We will revisit sharding if a measured single-writer bottleneck appears." This example explains a choice; do not copy it as your application's design.

If a later requirement changes a decision, retain the accepted record and add a new ADR with the changed context and alternatives. Add a superseded pointer to the old record. Commit each record with the actual change it justifies.

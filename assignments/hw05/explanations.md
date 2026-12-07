# HW05: simple explanations

Reconstructed teaching notes; read alongside the original brief, not as an official CMU text.

Replicas are separate processes. A variable in one process is not shared state, and a request after a write may hit another process. A passing single-process test says little about cross-process ownership.

An accepted message and a delivered notification are different events. A remote timeout does not tell you whether the remote accepted a request. Stable identities and explicit retry policy make such ambiguity testable; choose and defend your own architecture.

Rate limiting is a shared budget. Five requests per second per process becomes twenty with four replicas unless the system coordinates. Batching may satisfy user obligations with fewer service calls.

Throughput is completed useful work per time. It is only comparable under the same workload, dependencies, warmup and resources. Record failures and upstream distribution; a proxy that sends all traffic to one replica cannot demonstrate scaling.

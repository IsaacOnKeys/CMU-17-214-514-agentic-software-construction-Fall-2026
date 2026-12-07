# Reconstructed core API v3 — 3.0.0

HW5 release only. This extends the carried-forward v1/v2 contracts without new endpoint shapes or a new caller version. X-API-Version remains 1 or 2. Every guarantee applies to the whole service behind the proxy at 1–4 api replicas, including a replica stopping after a successful response. HW6 carries this exact contract forward.

## Distributed obligations

Tokens work across replicas. User/channel uniqueness, DM pair identity, seq order, read-after-successful-write, private-channel authorization, deletion/tombstones, capability read state and activity ordering remain correct across requests routed to different processes. Durable acknowledged data cannot depend on the lifetime of a replica. In-flight requests lost with a replica may fail and be retried; they must not corrupt state. v1/v2 do not promise exactly-once posts on ambiguous client retries. Failed mutations have no effects. Retain the old capability client and frontend. All public traffic goes through the supplied proxy and every response carries `X-Upstream`. No fixed container_name or host port on api replicas.

## Notification service protocol

`NOTIFY_URL` is the service base URL. POST {NOTIFY_URL}/notify with JSON `{"id":"stable-notification-id","userId":"recipient-id","messageIds":["m1"]}`. IDs are strings, messageIds is 1–100 distinct strings, serialized body <=32 KiB. 202 `{"id":"...","accepted":true}` means accepted for delivery; a healthy local simulator delivers immediately. Service-wide quota is **5 new notifications per rolling 1 second**, shared by all api replicas. 429 `{"error":"rate_limited"}` has Retry-After: 1. An identical repeated ID and payload returns the original 202 without consuming quota or redelivery. Reusing an ID with different content gives 409. 400 is permanent invalid input; 5xx/timeouts are ambiguous/transient and may be retried with the same stable ID. A POST response must not wait on a remote notifier or lose its durable message because the notifier is unavailable.

Local simulator GET /received?after=0 returns `{"received":[{"seq":1,"id":"n1","userId":"u2","messageIds":["m1"],"acceptedAt":"...","deliveredAt":"..."}]}` sorted by receipt seq. after is an integer receipt cursor. GET /stats returns cumulative `accepted`, `delivered`, `duplicates`, `rateLimited`, `failed`, `acks`. It never exposes passwords/tokens. Observations must be filtered to your run's unique users/message IDs; do not reset shared service state. The local service has no unauthenticated destructive reset. HW6 changes inspection endpoints; see its operations protocol at that release.

## Fixed DM guarantee and learner policy

Each accepted DM must be represented in at least one delivered notification to the other participant within **30 seconds** while the service is continuously healthy and accepting requests, under a burst of up to **100 DMs to one recipient**. A batch can contain multiple messageIds. No DM notification to the sender or uninvolved users. At most one delivered notification per (messageId, recipient) pair; batching and retry IDs must not cause duplicates. Under longer overload or outages, preserve messages and follow your frozen pending/retry/expiry policy; report any delayed or abandoned notification truthfully. The 30-second bound begins when a healthy accepting interval starts for pending work, provided input remains within that burst bound. No notification may reference nonexistent or unauthorized content. Channel notifications are learner-defined; a policy of none for channels is permitted with justification. Notification policy cannot weaken core or the DM guarantee.

NOTIFICATIONS.md must specify triggers, recipients, channel visibility, batching, identity, quota coordination, ordering, retries/backoff, failure detection, pending state durability, worker/replica loss, expiry and what users observe. Freeze the checkpoint-reviewed policy before main build. This assignment supplies protocol and infrastructure, not an outbox/broker solution.

## Fixed scaling acceptance

Use load/scaling.mjs and its fixed configuration and repeat protocol in load/README.md. Measure 1, 2 and 4 replicas on the same host/resources and dataset/workload, with all dependencies unchanged. Each step needs throughput >=1.25× the preceding step, errors <=1%, and evidence that every replica served requests. No absolute throughput target or synthetic delays to manufacture scaling. Persist raw measurements. This is a hardware-dependent acceptance exercise, not a promise the starter will pass. HW5 does not deploy to AWS.

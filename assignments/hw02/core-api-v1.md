# Reconstructed core API v1 — 1.0.0

This replaces the inaccessible CMU contract; the public HW2 brief supplies the educational scope, not these chosen endpoint details. Freeze this document and acceptance.md before implementation. HW3/HW5 extend this contract; do not read them yet.

## Transport and boot

The learner implements the server and frontend. `docker build -t selfstudy-api .` and `docker run --rm -p 3001:3001 -e PORT=3001 selfstudy-api` start a healthy server listening on 0.0.0.0 within 30 seconds. Only PORT is required; any storage configuration has documented safe local defaults. GET /api/health is public: 200 `{"ok":true}`. Persistent storage survives an ordinary process/container restart with the same documented volume. README documents volumes and AWS deployment. Tests must not depend on an empty global database or reset endpoint.

All bodies are JSON objects; response Content-Type is application/json. UTF-8 is used. IDs are opaque nonempty strings, never numbers; examples are illustrative. IDs are unique per entity kind, stable and never reused. Clients percent-encode path segments. Created timestamps are UTC ISO-8601 strings; ordering uses a server-assigned strictly increasing integer `seq` per conversation, not wall-clock uniqueness. Responses may add keys; clients ignore unknown keys. Unknown input keys are ignored except `x_` keys, which are reserved for later operational metadata. No student solution or internal architecture is prescribed.

## Authentication and validation

POST /api/users and POST /api/sessions are public. Every other /api route except health requires `Authorization: Bearer <token>`. Tokens are opaque, unpredictable, tied to exactly one user, valid across restart, and do not expire during an assignment run. No token, password or password hash appears in listings, messages or logs. Store passwords using a salted password hash, never plaintext. TLS is required for public cloud traffic; local HTTP is permitted.

`name`: case-sensitive ASCII `[A-Za-z0-9_-]`, 1–40 characters. `password`: 8–128 Unicode code points. `text`: 1–2,000 Unicode code points with at least one non-whitespace character, stored exactly. Missing, null, wrong-type or out-of-range required fields are invalid. No automatic trimming changes stored data. List responses have an outer object, e.g. `{"users": [...]}`. All lists are ordered by creation order unless stated otherwise. The server must accept valid JSON up to 32 KiB and reject larger bodies with 413; malformed JSON gets 400.

## Endpoints

| Request | Success and constraints |
|---|---|
| POST /api/users `{"name":"alice","password":"password1"}` | 201 `{"user":{"id":"u1","name":"alice"},"token":"opaque"}`; atomically unique name; duplicate 409 |
| POST /api/sessions same body | 200 same shape; unknown name/wrong password 401 |
| GET /api/me | 200 `{"id":"u1","name":"alice"}` |
| GET /api/users | 200 `{"users":[{"id":"u1","name":"alice"}]}`; all users; no secrets |
| POST /api/channels `{"name":"general"}` | 201 `{"id":"c1","name":"general"}`; atomically unique channel name; creator can immediately use it |
| GET /api/channels | 200 `{"channels":[{"id":"c1","name":"general"}]}`; all channels |
| POST /api/channels/c1/messages `{"text":"hello"}` | 201 message object below; any authenticated user may post |
| GET /api/channels/c1/messages?after=0&limit=50 | 200 `{"messages":[...]}`; any authenticated user may read |
| POST /api/dms `{"userId":"u2"}` | 200 `{"id":"d1","userIds":["u1","u2"]}`; distinct existing other user; pair unique, idempotent and symmetric; self 400 |
| GET /api/dms | 200 `{"dms":[...]}`; only pairs containing caller |
| POST /api/dms/d1/messages `{"text":"hi"}` | 201 message; caller must be one of the two participants |
| GET /api/dms/d1/messages?after=0&limit=50 | 200 `{"messages":[...]}`; participant only |

Message: `{"id":"m1","conversationId":"c1","senderId":"u1","text":"hello","seq":1,"createdAt":"2026-01-01T00:00:00.000Z"}`. `seq` is a positive integer unique within its conversation, increasing in the order messages are accepted. Concurrent requests have any one consistent order. An accepted POST has exactly one durable message; successful retries are separate messages in v1. GET returns messages with `seq > after` in increasing seq order, the first `limit` matches. `after` defaults to 0; `limit` to 50. Both must be decimal integers; after 0–9007199254740991, limit 1–100. Empty page is 200 with an empty array. A GET started after a successful POST sees it. Cross-conversation IDs must never retrieve another conversation's data. UserIds in a DM are sorted lexicographically by ID.

## Errors and precedence

Errors are `{"error":{"code":"invalid_input"}}`; an optional message is explanatory only. Status/code pairs: 400 invalid_input; 401 unauthorized (invalid/missing bearer) or invalid_credentials (session login); 403 forbidden (known DM of other users); 404 not_found; 409 name_taken; 413 too_large. Unknown routes return 404. For a known protected route, apply in this order: authenticate; validate syntax/types/path/query/body; look up requested resources; authorize; check uniqueness; mutate. An ID is any nonempty string of at most 128 characters without slash/control characters. A syntactically valid nonexistent conversation gives 404; an existing inaccessible DM gives 403. No rejected mutation may change state. Concurrent duplicate creation yields exactly one success and the rest 409, except DM creation, whose callers all receive the same pair.

## Two learner-designed capabilities

You must specify and implement **unseen messages** and **recent activity** in CAPABILITY.md. Core deliberately does not choose their routes, schemas, read-state meaning, aggregation, pagination, or clock/window rules. Specify all these, caller scope, ordering/ties, errors, persistence, idempotence, examples and edge cases. They must work for channels and DMs, preserve core behavior and account privacy, and permit an independent HTTP client and deterministic harness. Explain whether a caller's own posts count as unseen and when a read becomes effective. Recent activity must have an explicit, useful definition linked to messages/conversations, not an always-empty response. Freeze both at the checkpoint before main implementation. Tests must validate the chosen obligations, not an assumed design. CORE_ONLY=1 skips both capabilities.

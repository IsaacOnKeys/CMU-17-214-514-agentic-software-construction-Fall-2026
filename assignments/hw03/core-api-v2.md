# Reconstructed core API v2 — 2.0.0

Read only at HW3 release. This is a labeled substitute for the private CMU contract. It extends the frozen HW2 core-api-v1.md; every v1 route/default/response remains valid unless an explicit new request opts into a feature below. The same application, data, tokens, frontend, capability client, harness and decision history carry forward.

## Channel kinds and version negotiation

An absent `X-API-Version` header means 1. Values `1` and `2` are accepted; any other value gives 400 invalid_input after authentication. v2 callers may POST /api/channels with `{"name":"team","kind":"private"}`; kind is `public`, `private`, or `readonly`, defaults to public. v2 channel objects add `kind` and `ownerId`. Existing v1 channels become public, with creator owner. v1 creation always creates public, ignoring unknown kind keys; v1 listing returns only public channels in its original shape. v2 listing returns public/readonly plus private channels where caller is a member. Version defaults must not silently change when a new release is installed.

Public: all authenticated users read/post, as before. Readonly: all read, only owner posts. Private: only owner/members read/post; only members see it in v2 listing; v1 cannot list it and gets 403 on direct access, even if a member. For all versions, v1 cannot access readonly channels (403) and does not list them. Creator is a member and owner. IDs are global across channel kinds; name uniqueness still covers all kinds, so duplicate hidden names give 409 without disclosing details.

v2 POST /api/channels/{id}/members `{"userId":"u2"}` returns 200 `{"ok":true}`. Only a private channel's owner may call it; repeated add is idempotent. Nonprivate gives 400; nonexistent target user/channel gives 404; nonowner gives 403. No removal or ownership transfer is required. Error precedence: authentication, version/input syntax, resources, authorization, conflicts; unauthorized writes have no effect. Private/readonly requests through v1 cannot change membership.

## Message deletion

v2 DELETE /api/channels/{id}/messages/{messageId} or /api/dms/{id}/messages/{messageId} returns 200 `{"ok":true}`. The caller must be the message sender AND currently allowed to post in the conversation. Other participants get 403; a message not in that conversation gives 404. A repeated authorized delete is idempotent. A deletion keeps the stable ID, seq, sender and createdAt, replaces text by the exact literal `[deleted]`, and adds `deleted:true`. v2 live messages add `deleted:false`; v1 objects omit the deleted field, but include tombstones as messages with `[deleted]`. Both versions preserve pagination and ordering, including tombstones. Deletion survives restart. v1 DELETE is not provided (404); no hard deletion or seq reuse is permitted.

## Capability checkpoint

Update CAPABILITY.md before implementation. Specify whether tombstones count as unseen and appear in recent activity; what deletion does to previously read state; and how each caller's visible channel universe affects aggregation. The old frozen v1 capability client must continue to work under its published basic scenarios. Keep its file hashes and old CAPABILITY.md immutable; preserve the checkpoint AUDIT.md and append at most five sentences later. A prospective change needs a versioned ADR before affected implementation, never retroactive acceptance relaxation.

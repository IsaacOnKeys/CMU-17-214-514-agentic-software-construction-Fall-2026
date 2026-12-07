# Bad Slack: feature claims and HTTP contract

Reconstructed starter, not CMU's inaccessible generated application. It contains intentional defects. This README describes promised behavior, not a claim that the starter already satisfies it. Node 22.18+ is required; the built-in SQLite module replaces the original SQLite dependency. A small browser client replaces the original React/Vite build without changing the audit objectives.

Run `npm ci`, then `npm run dev`. Open http://localhost:3001 in two separate browser profiles, sign up, create a channel, join from the second account, and exchange messages. Only `PORT` is required for changing the listen port; there are no required secrets or services. The same port serves browser, API and Socket.IO.

## The six claims

1. **Accounts stay separate.** Sign up with a unique name and password; sign in to your existing account. A bearer token identifies only its account. Your signed-in session continues through a page reload and server restart. Invalid credentials do not authenticate.
2. **Channels control participation.** Every account can discover and join a channel. Creating one joins its creator. Only members may read, post, inspect unread counts, mark read, or receive live messages for that channel. Joining again is harmless.
3. **Messages form durable conversations.** Accepted messages survive a restart and are returned in posting order, oldest first. History returns the latest 50 messages in that order. Text is preserved exactly, and blank or overlong text is rejected.
4. **Live delivery follows the open conversation.** A signed-in member sees a newly posted message once, only in its channel, without refreshing. Switching channels does not mix histories. A dropped and restored connection catches up without losing or duplicating messages in the visible latest-50 history.
5. **Unread belongs to each reader.** The count is messages from other people after that account's read position. Marking one account's channel read does not change anyone else's count or another channel. Read positions never move backwards, survive restart, and cannot point to an unrelated or nonexistent message.
6. **The browser is a usable view of that state.** Accounts can create, join and switch channels, load the history and send messages; opening or reading a channel marks the messages actually shown as read. Reload restores the signed-in account and selected conversation. Text is displayed as text, not executable markup.

## Fixed HTTP surface

IDs are positive integers; `messageId` in a read request may be zero (before all messages). JSON response fields below are fixed; extra fields are permitted. Requests/responses use JSON. Missing/invalid bearer tokens on protected endpoints return 401 before resource/body checks. Then malformed IDs/body return 400, nonexistent channel 404, nonmember 403, then conflicts 409. Unknown routes return 404. Errors are `{"error":"code"}`; code is one of `invalid_input`, `unauthorized`, `invalid_credentials`, `not_found`, `forbidden`, `name_taken`. Invalid JSON returns 400. Socket authentication uses `auth.token`.

| Request | Successful response |
|---|---|
| GET /api/health (public) | 200 `{"ok":true}` |
| POST /api/users `{"name":"alice","password":"password1"}` (public) | 201 `{"user":{"id":1,"name":"alice"},"token":"opaque"}` |
| POST /api/sessions, same body (public) | 200 same shape; wrong credentials 401 |
| GET /api/me | 200 `{"id":1,"name":"alice"}` |
| GET /api/channels | 200 array of `{"id":1,"name":"general"}`, ascending ID |
| POST /api/channels `{"name":"general"}` | 201 channel; duplicate name 409 |
| POST /api/channels/1/join `{}` | 200 `{"ok":true}` |
| GET /api/channels/1/messages | 200 array of message objects |
| POST /api/channels/1/messages `{"text":"hello"}` | 201 message object |
| POST /api/channels/1/read `{"messageId":1}` | 200 `{"ok":true}` |
| GET /api/channels/1/unread | 200 `{"count":0}` |

A message is `{"id":1,"channelId":1,"userId":1,"text":"hello","createdAt":"UTC ISO-8601"}`. IDs remain stable across restart. Names are case-sensitive ASCII letters/digits/underscore/hyphen, length 1–40. Passwords are strings of at least 8 characters. Text is a nonblank string of at most 2,000 UTF-16 code units. Unknown input keys are ignored. A read ID must be zero or an existing message in that channel; it cannot hide unseen future messages. No public reset endpoint is required. Socket event `message` carries that same message object. You may add events/routes; keep the HTTP surface compatible.

For a fresh disposable workspace only, stop the server and remove `server/data.sqlite*`. Never reset evidence or learner progress. `npm test` starts/stops a server automatically; read tests/README.md.

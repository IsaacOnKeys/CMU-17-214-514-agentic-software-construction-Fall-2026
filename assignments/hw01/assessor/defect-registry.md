# Assessor only: seeded behavior registry

Reconstructed intentional defects, not a reconstruction of CMU's actual bug list. Do not hand this file, control results, or repairs to the learner before their own audit.

| Claim | Seeded fault | Independent observation |
|---|---|---|
| 1 | Tokens live only in process memory | Same bearer token fails after a normal server restart despite persistent users/messages |
| 2 | HTTP message/read routes omit membership enforcement | An authenticated nonmember reads/posts/changes read state |
| 3 | History sorts newest first | Two accepted messages are returned in reverse posting order |
| 4 | Server broadcasts to all sockets; browser appends without channel filtering, deduplication or recovery | Other channels/nonmembers see live payloads; reconnect misses messages |
| 5 | Read lookup selects the last reader of a channel; counts include own posts; marker can regress or jump beyond known messages | One reader clears another's count; own messages count; nonexistent/old marker accepted |
| 6 | Open history does not mark read; selected channel is not persisted; all live messages append into current view | Two profiles/channel switches/reload contradict promised browser state |

Additional contract-level boundary: default Express malformed-JSON errors are not the promised JSON schema. The static client uses textContent (safe) and signup uses parameterized SQL/salted scrypt (not intentional faults). Do not encourage repairs of code merely because it looks unfamiliar.

Starter-health expectations: npm run check succeeds; two smoke tests pass; the property is explicitly TODO. Claim checks intentionally fail. After repairs independently check HTTP, socket privacy/recovery, browser behavior and restart persistence. The six claims are the public bar; this registry is not a limit on valid learner findings.

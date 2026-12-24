---
id: PAT-005
name: API gateway
owner: Architecture review board
type: pattern
strength: should
---

Every API that another system calls goes through the group’s one gateway service, Amazon API Gateway. Each company has its own area on it.

1. The team registers the API in the catalogue, with its owner, version, documentation and data class.
2. The gateway checks who’s calling, with a short-lived token, and what they may ask for. The system behind it checks again.
3. It limits how often each caller can ask, and refuses anything that doesn’t fit the documentation.
4. It logs every call with one trace ID, and keeps customer data out of the log.
5. A public API also sits behind Cloudflare and the central edge. An internal one has no public address.
6. A breaking change is a new version. The old one keeps running until its end date.

The gateway doesn’t make sharing between companies all right. That still needs [PAT-001](pat-001-interface.md).

Meets: [PRI-011](../principles/pri-011-api-first.md), [STD-015](../standards/std-015-credentials.md), [STD-019](../standards/std-019-private.md), [STD-038.1](../standards/std-038-immutable-logging.md) and [STD-051](../standards/std-051-apis.md).

Why: one place to check, limit, watch and switch off every API.  
Passes: a system with no token is refused, and the refusal is logged.  
Fails: each team writes its own sign-in check for its API.

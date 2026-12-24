---
id: PAT-011
name: Handling failures safely
owner: Architecture review board
type: pattern
strength: must
---

Anything can fail halfway, so trying again must never do the thing twice.

1. Each request that changes something carries its own number, made once by the caller. The same number again gets the first answer, and not a second payment.
2. Saving the change and noting the event to send happen together, or not at all.
3. Every call has a time limit. Retries wait longer each time, and stop.
4. If the result isn’t known, it’s marked “not known” and looked up. It isn’t sent again under a new number.
5. When something it relies on keeps failing, stop calling it and fall back to the agreed minimum.
6. What can’t be handled goes to a queue that a person looks at.
7. The two sides are compared every day, and any difference has an owner.

Meets: [PRI-008](../principles/pri-008-failure.md) and [STD-040](../standards/std-040-incident-response.md).

Why: customers forgive a wait, and not being charged twice.  
Passes: the connection drops, the app sends the same number again, and one payment goes.  
Fails: a timeout sends the payment again as a new one.

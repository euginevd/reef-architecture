---
id: PAT-001
name: Share through one approved interface
owner: Chief information security officer
type: pattern
strength: must
---

Share through one approved interface. When one company needs something from another:

1. The companies agree the purpose, and privacy and legal confirm it’s allowed.
2. The company that owns the data publishes one narrow interface through the platform’s hub, logged on both sides.
3. It returns the smallest answer that works, such as yes or no.
4. The interface has an owner and a yearly review.

A copied database or direct database access doesn’t count as an interface. Some data can never be shared at all ([STD-011](../standards/std-011-prohibited-data-sharing.md)).

Why: the companies are separate, so each share needs a reason and someone who answers for it.  
Passes: UnderCover asks a yes or no question through the hub, with the customer’s consent.  
Fails: the bank sends UnderCover a list of its customers every night.

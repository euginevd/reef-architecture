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

![One company asks a small question and gets a small answer](../docs/images/interface.svg)

A copied database or direct database access doesn’t count as an interface. Some data can never be shared at all ([STD-010.2](../standards/std-010-interfaces.md)). The first one that follows this is the [account check](../designs/account-check.md).

Meets: [STD-009](../standards/std-009-company-isolation.md) and [STD-010](../standards/std-010-interfaces.md).

Why: the companies are separate, so each share needs a reason and someone who answers for it.  
Passes: UnderCover asks a yes or no question through the hub, with the customer’s consent.  
Fails: the bank sends UnderCover a list of its customers every night.

---
id: PAT-006
name: Replacing old systems step by step
owner: Architecture review board
type: pattern
strength: should
---

Move off an old system one piece at a time, and never all in one weekend.

1. Put an interface in front of the old system, so nothing calls it directly.
2. Pick one piece, such as a product, and build it in the new system.
3. Run both side by side, and compare the results until they match for an agreed time.
4. Move the customers across in small groups, with a way back for each.
5. One system holds the master copy of each record at any time, and everyone knows which.
6. Switch that piece off in the old system, then start the next. The last step is the old one’s switch-off date.

[Replacing core banking](../designs/core-banking.md) is the first use, and [Payments and cards](../designs/payments.md) follows it.

Meets: [PRI-010](../principles/pri-010-change.md), [PRI-011](../principles/pri-011-api-first.md) and [STD-052](../standards/std-052-switch-off.md).

Why: a problem touches one piece and a few customers, and can be undone.  
Passes: term deposits move first, and the totals match every day for a month.  
Fails: every account moves on one night, with no way back.

---
id: PAT-007
name: Data platform for reporting
owner: Architecture review board
type: pattern
strength: should
---

Reports run on copies in the data platform, and never on the system that serves customers.

1. Each company has its own area. Nothing joins customers across companies.
2. Data arrives by event or overnight file ([PAT-002](pat-002-integration.md)), and is checked for missing and odd rows.
3. Every table has an owner, a class, a source and a time limit. It isn’t loaded without them.
4. Names and numbers are masked unless the person’s job needs them, and every look at Restricted data is logged.
5. A figure sent to a regulator can be traced back to its source.
6. Deleting a record at the source deletes it here too.

Meets: [PRI-005](../principles/pri-005-data-owners.md), [STD-001](../standards/std-001-residency.md), [STD-006](../standards/std-006-data-loss.md), [STD-007.1](../standards/std-007-data-retention.md), [STD-009.1](../standards/std-009-company-isolation.md) and [STD-010.3](../standards/std-010-interfaces.md).

Why: reports don’t slow customers down, and a copy is as safe as the original.  
Passes: the monthly report runs on last night’s copy, with names masked.  
Fails: an analyst downloads the customer table to a laptop.

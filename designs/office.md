# Back office

The two systems every company needs to run, whatever it sells. [Business 1](../docs/business.md#1-capabilities) lists finance and people as shared functions. Both are in use. The steps and money rules below are a new design, and that part hasn’t been built, tested or approved by anyone.

## Design

The [Finance system](../systems/finance-system.md) does the accounts, invoices and buying. The [People system](../systems/people-system.md) does staff records and payroll. Each file has its owner, class and tier.

**Joining, moving and leaving starts in the people system:**

| When | What happens | By when |
| --- | --- | --- |
| Someone joins | Their record goes to SailPoint, which sets up their sign-in and the access their role comes with. Their manager approves anything more | Their first day |
| Someone moves | The old role’s access goes, and the new role’s comes | The day they move |
| Someone leaves | Everything goes at once, because it all hangs off one sign-in | The day they leave |
| A contractor | The same, with a sponsor in the group and an end date | The end date |

This is how [POL-003](../policies/pol-003-access-control.md) clauses 2 and 5 get done. The sign-in side is in [Identity](../platforms/identity.md).

**Money rules:**

- **Two people:** nobody can add a supplier and pay it, or change their own pay ([POL-003](../policies/pol-003-access-control.md), clause 4).
- **Staff pay:** the people team prepares it, finance approves it, and nobody approves their own.
- **New bank details:** a change to where a supplier gets paid is checked by ringing a number already on file, never one in the request.
- **No customer names:** each company’s main systems send finance daily totals only ([STD-010.3](../standards/std-010-interfaces.md)).
- **Separate books:** each company has its own, and the group adds them up.

## What it uses

- **Blueprint:** [Bought service](../blueprints/bought-service.md).
- **Patterns:** [PAT-004](../patterns/pat-004-zero-trust.md) for sign-in, and [PAT-002](../patterns/pat-002-integration.md) for the daily totals.
- **Standards:** [STD-010.3](../standards/std-010-interfaces.md), [STD-013.1](../standards/std-013-sign-on.md), [STD-014](../standards/std-014-read-only.md) and [STD-042](../standards/std-042-supplier-risk.md).

## Trade-offs

- **Main threats:** Someone changes a supplier’s bank details, or a leaver keeps access. Two people and one sign-in answer these.
- **Simpler option:** Doing it by hand, which misses leavers.
- **What can be swapped:** Each system is a subscription. The daily totals are plain files, so finance could move without the companies changing.
- **Tier and cost:** Important. The two systems’ costs are in their files, and the new steps aren’t costed.

## Who owns it

The head of finance owns the finance system, and the head of people owns the people system.

## Rules it meets

- [POL-003](../policies/pol-003-access-control.md), clauses 2, 4 and 5
- [STD-010.3](../standards/std-010-interfaces.md), because finance only gets daily totals
- [OBL-06](../compliance/obligations.md#obl-06) and [OBL-11](../compliance/obligations.md#obl-11), for staff records

## Expected test results

No test has been run. A test should show: a leaver’s sign-in is off the same day, and one person can’t both add and pay a supplier.

## Not known yet

- The vendors, because none is named.

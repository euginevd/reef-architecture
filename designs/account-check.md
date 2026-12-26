# Account check

With the customer’s consent, UnderCover asks Reef Bank whether their account is valid, and the bank says yes or no. It’s the first use of [PAT-001](../patterns/pat-001-interface.md).

![One company asks a small question and gets a small answer](../docs/images/interface.svg)

- **Use it for:** checking a customer’s bank account with another company in the group.
- **Used by:** UnderCover, which asks, and Reef Bank, which answers. The first use would be sending back a premium when a customer cancels.
- **Status:** designed. It isn’t built, tested or approved, and [it might not be needed](#not-known-yet).

## From the board to operations

Rules come down this table, and evidence goes back up it.

| Level | What it settles for this check | Where |
| --- | --- | --- |
| Board | Very low appetite for customer data reaching another company | [Risk 2](../risk/appetite.md#2-appetite) |
| Enterprise | Companies are kept apart, and share only through one approved interface | [POL-009.5](../policies/pol-009-privacy.md), [STD-009.1](../standards/std-009-company-isolation.md) and [PAT-001](../patterns/pat-001-interface.md) |
| Domains | The requirement, the data each company holds, the interface, and the network between them | [REQ-01](../docs/requirements.md#req-01), [Data](../docs/data.md), [INT-01](../docs/application.md#int-01) and [Network](../platforms/network.md) |
| Solution | The design below, its two reviews, and who accepts the risk that’s left | [Assurance 4.1](../docs/assurance.md#41-example-review) and [Risk 3.1](../risk/strategy.md#31-sign-off) |
| Operations | Who sees the alert, and what happens next | [Monitoring](../platforms/monitoring.md) and [Incidents](../risk/incidents.md) |

## Design

| Part | Design |
| --- | --- |
| Purpose | UnderCover confirms a customer’s bank account before it sends money there. travel-claims pays to a PayID, so it doesn’t use this check |
| Consent | The customer agrees each time, and UnderCover sends the record of it. Anyone who says no can prove the account another way |
| What UnderCover sends | The account number, the name on it and the consent record. Nothing about the trip, a claim or anyone’s health |
| What the bank answers | Yes if the account is open and in that name, and no if it isn’t. It gives no reason, balance or other detail, and a suspicious matter report never changes the answer |
| Who can ask | UnderCover’s own identity and nobody else’s, through the platform’s hub and firewall, then the bank’s area on the group’s one gateway |
| Limit on tries | Three a day for each customer, and a daily cap for UnderCover as a whole. Past either one, the bank refuses and security gets an alert |
| Logs | Both companies record who asked, when, the consent and the answer, with the account number masked |
| Review | Every year, for whether it’s still needed |
| Recovery tier | Standard. If the check is down, UnderCover’s staff confirm the account by hand |

## What it uses

- **Blueprint:** [API service](../blueprints/api-service.md).
- **Patterns:** [PAT-001](../patterns/pat-001-interface.md), [PAT-005](../patterns/pat-005-api-gateway.md) and [PAT-011](../patterns/pat-011-safe-failure.md).
- **Standards:** [STD-009.1](../standards/std-009-company-isolation.md), [STD-010](../standards/std-010-interfaces.md), [STD-015](../standards/std-015-credentials.md), [STD-038.1](../standards/std-038-immutable-logging.md) and [STD-051](../standards/std-051-apis.md).

## Trade-offs

- **Main threats:** Someone guesses account numbers, or UnderCover’s identity is stolen. The limit on tries and the bank’s alert catch both.
- **Simpler option:** The banks’ own name check. It’s compared first.
- **What can be swapped:** The rule for a yes, and the bank’s area on the gateway, are the bank’s own, so nothing is tied to a supplier.
- **Tier and cost:** Standard. Cost not known yet.

## Who owns it

Reef Bank, with a named system owner. UnderCover’s head of claims operations answers for how it’s used.

## Rules it meets

- [OBL-11](../compliance/obligations.md#obl-11), the Privacy Act
- [POL-009.5](../policies/pol-009-privacy.md), because one company never sees another’s customers without a lawful reason and approval

## Expected test results

No test has been run. A test should show:

- **Another company asks:** refused.
- **No consent:** refused.
- **Too many tries:** refused.
- **Everything in order:** yes or no, and nothing else.

Refused means no answer at all, so nobody can mistake it for a no. The example records for this check are in [DEC-01](../decisions/dec-01-bank-answers.md), [Assurance 4.1](../docs/assurance.md#41-example-review) and [Risk 3.1](../risk/strategy.md#31-sign-off).

## Not known yet

- Whether it gets built. The banks’ own name check may do the job, so that’s compared first ([DEC-01](../decisions/dec-01-bank-answers.md)).
- The daily cap for UnderCover, which the bank’s system owner sets before the build.
- When it’s built. No repo has it yet.

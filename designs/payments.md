# Replacing Payments and cards

How Reef Bank moves off [Payments and cards](../systems/payments.md) before its support ends on 31 December 2029, one kind of payment at a time. It stays where it is until then ([DEC-30](../decisions/dec-30-own-centres.md)).

![Each kind of payment moves by itself, and can go back](../docs/images/payments.svg)

## Design

| Step | It’s done when | By |
| --- | --- | --- |
| 1. Recommend | The head of payments has compared the choices, with a cost, and it goes to [Approvals](../docs/approvals.md) | 30 June 2027 |
| 2. Tender | The requirements are written and the tender is out | 30 September 2027 |
| 3. Pick | A product is chosen, its supplier is assessed, and APRA is told | 31 March 2028 |
| 4. Interface first | Everything that sends a payment goes through one set of APIs, and not the old system directly | 30 June 2028 |
| 5. First kind moves | It has run in the new system for a month, and every payment matched | 31 December 2028 |
| 6. The rest move | Nothing is sent through the old system | 30 September 2029 |
| 7. Switch it off | The old system is off, and its records are kept for as long as the law asks | 31 December 2029 |

**The order,** simplest first: transfers inside the bank, regular payments such as wages and bills, instant payments, overseas payments, then cards.

- **Sent once:** each payment goes through one system only, and a table says which. A payment is never sent again until someone knows the first one failed.
- **Every day:** both systems are matched with core banking and with each payment network. A difference of one cent stops the next move.
- **Going back:** new payments of that kind return to the old system. Ones already sent are finished where they started.
- **Scam checks come too:** no kind moves until its name check, holds and reversals work in the new system ([Scams](scams.md)).
- **Not at the same time as core banking:** the two never move in the same month, and both use the same interface.
- **If it runs late:** Reef Bank’s board hears by 31 December 2028 if the first kind hasn’t moved. Paying for longer support would take a new decision.

## What it uses

- **Blueprint:** [Critical service](../blueprints/critical-service.md) for new payments, and [API service](../blueprints/api-service.md) for the interface in front.
- **Patterns:** [PAT-002](../patterns/pat-002-integration.md), [PAT-005](../patterns/pat-005-api-gateway.md), [PAT-006](../patterns/pat-006-step-wise.md), [PAT-010](../patterns/pat-010-two-regions.md) and [PAT-011](../patterns/pat-011-safe-failure.md).
- **Standards:** [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-005](../standards/std-005-test-data.md), [STD-022](../standards/std-022-change-control.md), [STD-041](../standards/std-041-immutable-backups.md), [STD-042](../standards/std-042-supplier-risk.md), [STD-051](../standards/std-051-apis.md) and [STD-052](../standards/std-052-switch-off.md).

## Trade-offs

- **Main threats:** A payment sent twice, lost or changed on the way. One system for each payment, daily matching and encryption answer these.
- **Simpler option:** One big weekend, with no way back if it goes wrong.
- **What can be swapped:** Everything goes through the group’s own APIs, so the new product can be swapped too.
- **Tier and cost:** Critical. Cost not known yet, and the recommendation brings one.

## Who owns it

Reef Bank’s head of payments.

## Rules it meets

- [OBL-01](../compliance/obligations.md#obl-01) and [OBL-02](../compliance/obligations.md#obl-02), because payments are a critical operation ([OPS-01](../risk/critical-operations.md#ops-01))
- [OBL-03](../compliance/obligations.md#obl-03), because a new supplier is a material one, and APRA is told
- [OBL-17](../compliance/obligations.md#obl-17), the scams rules, and [OBL-21](../compliance/obligations.md#obl-21), the card standard
- [RISK-10](../risk/risks.md#risk-10), ageing systems, is the risk it answers

## Expected test results

No test has been run. A test should show: no payment is sent twice when a system fails halfway, a kind can go back inside an hour, and losing Sydney doesn’t stop one that has moved.

## Not known yet

- Which product replaces it, and whether one product does both payments and cards.
- Where cards run. Card numbers aren’t allowed on the landing zone ([Card data](cards.md)), so it’s a bought service, the data centres, or a change to that rule.
- What each payment network has to approve, and how long that takes.
- Whether the bank has the people to run this tender and core banking’s in the same year.

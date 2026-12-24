# Replacing core banking

How Reef Bank moves off its core banking system before support ends on 30 June 2031, one product at a time ([DEC-27](../decisions/dec-27-core-banking.md)).

![Each product moves by itself, and can go back](../docs/images/core-banking.svg)

## Design

| Step | What happens | It’s done when |
| --- | --- | --- |
| 1. Interface first | Every system that reads core banking goes through one set of APIs and events, and not its database | Nothing calls the old system directly |
| 2. Pick a product | Start with one that has few links to others, such as term deposits | Its rules, reports and limits are written down |
| 3. Build it | In the new system, on the landing zone, in both regions | It passes a dated recovery test |
| 4. Side by side | Both systems work out every balance and every bit of interest, and the old one is still the master | The totals match every day for a month |
| 5. Move customers | Staff accounts first, then small groups. The master copy moves with each group | Each group has been stable for two weeks |
| 6. Switch it off there | That product closes in the old system, and the next one starts | Nothing has read it there for a month |
| 7. The last one | The old system is switched off, and its records are kept for as long as the law asks | By June 2031 |

**The order,** simplest first: term deposits, savings, everyday accounts, then loan accounts. Payments moves on [its own plan](payments.md).

- **One master at a time:** every account is owned by one system, and a table says which. Money never moves in both.
- **Going back:** a group can return to the old system until its product closes there. Going back is rehearsed.
- **Every night:** the two systems are compared account by account. A difference of one cent stops the next move.
- **One view of each customer:** the new system can show APRA everything a depositor holds, across both systems, on any day of the move ([OBL-24](../compliance/obligations.md#obl-24)).
- **What stays the same:** account numbers, cards and the app, so customers have nothing to do.
- **Stop points:** after any product, the bank can pause safely with both systems running.

## What it uses

- **Blueprint:** [Critical service](../blueprints/critical-service.md) for the new system, and [API service](../blueprints/api-service.md) for the interface in front.
- **Patterns:** [PAT-002](../patterns/pat-002-integration.md), [PAT-005](../patterns/pat-005-api-gateway.md), [PAT-006](../patterns/pat-006-step-wise.md), [PAT-010](../patterns/pat-010-two-regions.md) and [PAT-011](../patterns/pat-011-safe-failure.md).
- **Standards:** [STD-001](../standards/std-001-residency.md), [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-005](../standards/std-005-test-data.md), [STD-022](../standards/std-022-change-control.md), [STD-041](../standards/std-041-immutable-backups.md), [STD-051](../standards/std-051-apis.md) and [STD-052](../standards/std-052-switch-off.md).

## Trade-offs

- **Main threats:** Money lost or doubled between two systems, or data stolen on the way. One master, nightly matching and encryption answer these.
- **Simpler option:** One big weekend, turned down in [DEC-27](../decisions/dec-27-core-banking.md).
- **What can be swapped:** Everything goes through the group’s own APIs, so the new product can be swapped too.
- **Tier and cost:** Critical. Cost not known yet.

## Who owns it

Reef Bank’s head of banking operations.

## Rules it meets

- [OBL-01](../compliance/obligations.md#obl-01) and [OBL-02](../compliance/obligations.md#obl-02), because deposits are a critical operation ([OPS-02](../risk/critical-operations.md#ops-02))
- [OBL-03](../compliance/obligations.md#obl-03), because a new supplier is a material one, and APRA is told
- [RISK-10](../risk/risks.md#risk-10), ageing systems, is the risk it answers

## Expected test results

No test has been run. A test should show: the two systems agree to the cent, a group can go back inside an hour with nothing lost, and losing Sydney doesn’t stop a product that has moved.

## Not known yet

- Which product replaces it. It goes through the [third-party lifecycle](../docs/suppliers.md), and nobody has picked.
- What it costs, and when each product moves. The tender starts by 30 September 2027, and a product is picked by 30 June 2028.
- How long each kind of old record has to be kept.

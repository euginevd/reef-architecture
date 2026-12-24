# Lending

How someone applies for a home loan or a personal loan with Reef Bank, and how the bank decides.

![A computer gathers and checks, and a person decides the loan](../docs/images/lending.svg)

## Design

| Step | What happens | Where |
| --- | --- | --- |
| 1. Apply | The customer signs in, then says what the loan is for, what they earn, spend and owe | The bank’s app, website or a branch |
| 2. Ask | The bank asks enough to know what the customer needs and can afford, and more when an answer looks odd | Lending |
| 3. Check | Pay slips and bank statements back up what the customer said. A credit check goes to a credit bureau, with their permission | Lending |
| 4. Assess | Code works out whether they can repay without hardship, and tests it at a higher interest rate. It also says whether this loan suits what they asked for | Lending |
| 5. Decide | A lending officer reads the assessment, then says yes, no or not yet, and writes down why | Lending |
| 6. Tell | The customer gets the answer and the reason. They can ask for a copy of the assessment, and for a second person to look | The app, email or a branch |
| 7. Pay out | The loan is opened and the money goes once, after the contract is signed | Core banking |

- **Never unsuitable:** the bank can’t lend if the customer couldn’t repay without real hardship, or the loan doesn’t meet their need. That’s the law, and no person can overrule it.
- **The assessment:** it’s written before the contract. The customer can ask for a free copy for seven years after the loan starts. It’s due before they sign if they ask by then, and otherwise within 7 or 21 business days, depending on how long it’s been.
- **No AI decides:** the sums are plain code that anyone can check. An agent isn’t part of this design.
- **Fair:** results are compared between groups of customers every quarter, and the head of lending has to explain any gap ([STD-031.2](../standards/std-031-agent-evaluation.md) asks the same of an AI).
- **Kept apart:** a customer’s travel or health claims are never looked at ([STD-010.2](../standards/std-010-interfaces.md)).
- **If it’s down:** applications wait, and nobody loses their place. Recovery tier: Important.

## What it uses

- **Blueprint:** [Web app](../blueprints/web-app.md), for the application.
- **Patterns:** [PAT-002](../patterns/pat-002-integration.md) between the bank’s systems, [PAT-003](../patterns/pat-003-sign-in.md) for the customer and [PAT-011](../patterns/pat-011-safe-failure.md) for paying out once.
- **Standards:** [STD-001](../standards/std-001-residency.md), [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-013.2](../standards/std-013-sign-on.md), [STD-028](../standards/std-028-human-oversight.md), [STD-038](../standards/std-038-immutable-logging.md) and [STD-051](../standards/std-051-apis.md).

## Trade-offs

- **Main threats:** False pay slips, a borrowed identity, or staff approving a friend. Checks at the source and a named officer answer these.
- **Simpler option:** Keeping today’s system as it is, once it’s compared with this.
- **What can be swapped:** The sums are the bank’s own code. The credit bureau can change.
- **Tier and cost:** Important. Cost not known yet.

## Who owns it

Reef Bank’s head of lending.

## Rules it meets

- [OBL-22](../compliance/obligations.md#obl-22), lending responsibly
- [OBL-11](../compliance/obligations.md#obl-11), because the bank says what a computer works out and what a person decides
- [RISK-08](../risk/risks.md#risk-08), unfair treatment, is the risk it answers

## Expected test results

No test has been run. A test should show: a loan someone can’t afford is refused, no loan is paid out without a person’s name on the decision, a customer gets their assessment on time, and sending the same payout twice pays it once.

## Not known yet

- How today’s lending system does each step, because nobody has compared it with this.
- The higher interest rate the test uses.
- Which credit bureau the bank uses.

## Sources

Read on 24 December 2026: ASIC’s [guide to responsible lending, RG 209](https://download.asic.gov.au/media/edkco1bq/rg209-published-9-december-2019-20261123.pdf), and the [National Consumer Credit Protection Act 2009](https://www.legislation.gov.au/C2009A00134/asmade/2009-12-15/text/original/epub/OEBPS/document_1/document_1.html), sections 130 to 133. The Act was read as it was first made, so a lawyer would check the current one.

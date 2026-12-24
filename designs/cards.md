# Card data

Where card numbers are allowed to be, so the smallest number of systems has to meet the Payment Card Industry Data Security Standard (PCI DSS). The version checked is 4.0.1.

## A marker for cards

Restricted gets a third marker in [Data 1](../docs/data.md#1-classes), **card**, beside tipping-off and health. It covers the full card number, and the name and expiry date when they’re kept with it.

## Design

| Rule | Design |
| --- | --- |
| One home | Full card numbers live only in Payments and cards, in the data centres, in a network zone of their own |
| Everywhere else | Other systems get a stand-in number that’s no use to a thief, or the last four digits |
| Never kept | Security codes, PINs and magnetic stripe data, once a payment is approved. Encrypting them doesn’t make it all right. The one exception is what the bank needs to issue its own cards |
| Can’t be read | Any stored card number is encrypted with the group’s own keys ([STD-003.2](../standards/std-003-encrypted-everywhere.md)) |
| On a screen | At most the bank’s code at the front and the last four digits, unless someone’s job needs more |
| Remote access | Card numbers can’t be copied out |
| Cloud and AI | No card numbers on the landing zone, in a prompt or in an agent’s memory. aml-agents already keeps the last four digits only |
| A map | A diagram of everywhere card data goes, updated when something changes and checked every year |

- **UnderCover and Health Assist:** customers pay on a payment company’s own page, so the card number never reaches either company. No payment company is named.
- **Separate zone:** PCI DSS doesn’t insist on one. Without it, the whole network has to meet the standard.

## What it uses

- **Blueprint:** [Data-centre system](../blueprints/data-centre-system.md). Card numbers stay there.
- **Patterns:** [PAT-004](../patterns/pat-004-zero-trust.md) for the staff who can see them.
- **Standards:** [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-009](../standards/std-009-company-isolation.md), [STD-019](../standards/std-019-private.md) and [STD-038](../standards/std-038-immutable-logging.md).

## Trade-offs

- **Main threats:** Card numbers copied out of the zone, or typed into the wrong system. The zone, the stand-in numbers and a yearly search answer these.
- **Simpler option:** No separate zone, which puts the whole network under the card standard.
- **What can be swapped:** The stand-in numbers belong to the bank, so the card processor can change.
- **Tier and cost:** Critical, the same as Payments and cards. Cost not known yet.

## Who owns it

Reef Bank’s head of payments, with the chief information security officer for the controls.

## Rules it meets

- [OBL-21](../compliance/obligations.md#obl-21), PCI DSS

## Expected test results

No test has been run. A test should show: a search finds no card number outside the zone, a system on the landing zone can’t reach the zone, and a screen shows no more than the bank’s code and the last four digits.

## Not known yet

- Which kind of PCI assessment the bank needs, because it depends on how many cards it handles.
- When one was last done.
- Which payment company UnderCover and Health Assist use.

## Sources

Read on 24 December 2026: the PCI council’s own [self-assessment form](https://listings.pcisecuritystandards.org/documents/PCI-DSS-v4-0-SAQ-D-Service-Provider.pdf) for the requirements, and its [note on security codes](https://www.pcisecuritystandards.org/faqs/1280/). The form is for version 4.0, and 4.0.1 only clarified it.

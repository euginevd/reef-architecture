# Card data

Where card numbers are allowed to be, so the smallest number of systems has to meet the Payment Card Industry Data Security Standard (PCI DSS). The version checked is 4.0.1. The design is *proposed*, apart from what a law or a scheme asks for. Nothing here has been built, tested or approved by anyone.

## A marker for cards

Restricted gets a third marker in [Data 1](../docs/data.md#1-classes), **card**, beside tipping-off and health. It covers the full card number, and the name and expiry date when they’re kept with it.

## Design

| Rule | Design |
| --- | --- |
| One home | Full card numbers live only in Payments and cards, in the data centres, in a network zone of their own |
| Everywhere else | Other systems get a stand-in number that’s no use to a thief, or the last four digits |
| Never kept | Security codes, PINs and magnetic stripe data, once a payment is approved. Encrypting them doesn’t make it all right. The one exception is what the bank needs to issue its own cards |
| Can’t be read | Any stored card number is encrypted with the group’s own keys ([STD-004](../standards/std-004-group-held-encryption-keys.md)) |
| On a screen | At most the bank’s code at the front and the last four digits, unless someone’s job needs more |
| Remote access | Card numbers can’t be copied out |
| Cloud and AI | No card numbers on the landing zone, in a prompt or in an agent’s memory. aml-agents already keeps the last four digits only |
| A map | A diagram of everywhere card data goes, updated when something changes and checked every year |

- **UnderCover and Health Assist:** customers pay on a payment company’s own page, so the card number never reaches either company. No payment company is named.
- **Separate zone:** PCI DSS doesn’t insist on one. Without it, the whole network has to meet the standard.

## Who owns it

Reef Bank’s head of payments, with the chief information security officer for the controls.

## Rules it meets

- [OBL-21](../compliance/obligations.md#obl-21), PCI DSS
- [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-004](../standards/std-004-group-held-encryption-keys.md), [STD-009](../standards/std-009-company-isolation.md) and [STD-020](../standards/std-020-central-ingress-and-egress.md)

## Expected test results

No test has been run. A test should show: a search finds no card number outside the zone, a system on the landing zone can’t reach the zone, and a screen shows four digits.

## Not known yet

- Which kind of PCI assessment the bank needs, because it depends on how many cards it handles.
- When one was last done.
- Which payment company UnderCover and Health Assist use.

## Sources

Read on 24 December 2026: the PCI council’s own [self-assessment form](https://listings.pcisecuritystandards.org/documents/PCI-DSS-v4-0-SAQ-D-Service-Provider.pdf) for the requirements, and its [note on security codes](https://www.pcisecuritystandards.org/faqs/1280/). The form is for version 4.0, and 4.0.1 only clarified it.

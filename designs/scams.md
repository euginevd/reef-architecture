# Scams

How Reef Bank stops a customer losing money to a scam, and what it does when one gets through. The Scams Prevention Framework covers the bank only, not UnderCover or Health Assist. The design is *proposed*, apart from what a law or a scheme asks for. Nothing here has been built, tested or approved by anyone.

![A payment is checked before it leaves, and chased when it was a scam](../docs/images/scams.svg)

## Design

| Step | What happens | Where | How fast |
| --- | --- | --- | --- |
| 1. Check the name | Before a transfer goes, the customer sees whether the name matches the account. If it doesn’t, they get a warning and the chance to stop | Payments and cards, which asks the other bank | Just before the transfer |
| 2. Watch | Payments get a scam check, and so do account changes such as a new phone number or sign-in | Financial crime systems | Before the money goes (*proposed*) |
| 3. Step in | A high-risk payment gets a warning, a hold or a limit, in proportion to the risk | Payments and cards | A first payment to someone new can be held for up to 24 hours (*proposed*) |
| 4. Ask | The bank contacts the customer to find out if it’s a scam | The scams team | As soon as practicable |
| 5. Decide | A person decides whether it’s a scam, and writes down why | The scams team | 28 days at most |
| 6. Get it back | The bank asks the other bank to reverse the payment | Payments and cards | 3 business hours after it’s found to be a scam |
| 7. Tell the customer | What happened, then whether the money came back and how to complain | The scams team | 1 business day, then within 23 business days of asking the other bank |

**When the money lands in a Reef Bank account:** it answers the other bank and restricts the account within 1 business hour, helps reverse the payment within 21 business days, and reports back a business day later. BPAY, SWIFT and credit card payments don’t have the 3-hour limit, only “as soon as practicable”.

- **Yearly sign-off:** a senior officer of the bank certifies its scam policies in writing. *Proposed* as Reef Bank’s chief executive. Those records are kept for at least six years.
- **Customers can:** report a scam at any hour (*proposed*), complain to the bank, then go to the Australian Financial Complaints Authority (AFCA).
- **Kept apart from aml-agents:** it looks at money laundering alerts, not scams. If a scam also looks like laundering, the case goes to that team as well. What the bank tells the customer never mentions a suspicious matter report ([STD-011](../standards/std-011-prohibited-data-sharing.md)).
- **Where customers see it:** in the app, on the website, by phone and in branches ([Customer channels](channels.md)).
- **No AI decides:** a person makes every scam decision ([STD-028](../standards/std-028-human-oversight.md)).

## Who owns it

Reef Bank’s head of financial crime owns the design and runs the scams team. The head of payments owns the name check, the holds and the reversals.

## Rules it meets

- [OBL-17](../compliance/obligations.md#obl-17), the Scams Prevention Framework
- [STD-011](../standards/std-011-prohibited-data-sharing.md) and [STD-028](../standards/std-028-human-oversight.md)
- [RISK-07](../risk/risks.md#risk-07) is the risk it answers

## Expected test results

No test has been run. A test should show: a wrong name brings up a warning, a high-risk first payment is held, a genuine payment is let go, and a request from another bank is answered inside the hour.

## Not known yet

- How scams get reported to the Australian Competition and Consumer Commission (ACCC), because those rules aren’t made yet.
- Whether Reef Bank has joined AFCA for this, which has been required since 1 September 2026.

## Sources

Read on 24 December 2026: the [banking code](https://www.legislation.gov.au/F2026L01776/asmade), the [common code](https://www.legislation.gov.au/F2026L01772/asmade), the [Act](https://www.legislation.gov.au/C2025A00015/asmade), and the [ACCC’s](https://www.accc.gov.au/about-us/scams-prevention-framework) and [ASIC’s](https://www.asic.gov.au/regulatory-resources/scams/scams-prevention-framework) pages for the dates.

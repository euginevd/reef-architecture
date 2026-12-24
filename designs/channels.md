# Customer channels

How customers reach each company, and how it knows it’s them. The four systems below are in use. How they sign customers in is a new design, and that part hasn’t been built, tested or approved by anyone.

![Whichever way a customer comes in, the same check happens before anything risky](../docs/images/channels.svg)

## Design

| Company | Ways in |
| --- | --- |
| Reef Bank | Mobile app, website, contact centre and 150 branches |
| UnderCover | Website for quotes and policies, contact centre, and the travel-claims portal once it’s live |
| Health Assist | Member app and website, and contact centre |

The systems behind them are [Digital banking](../systems/digital-banking.md), [UnderCover website](../systems/undercover-website.md), [Member app](../systems/member-app.md) and [Contact centre](../systems/contact-centre.md). Each file has its owner, class and tier.

All four are in use. Digital banking is Critical because it’s how most payments start ([OPS-01](../risk/critical-operations.md#ops-01)). The contact centre is one service with a separate area for each company, so nobody at one can see another’s calls.

**Signing in:**

- **The same way everywhere:** [PAT-003](../patterns/pat-003-sign-in.md) says how, from the passkey to the second check for risky things. A customer of two companies has two sign-ins, because the companies are kept apart.
- **If a region is lost:** the bank’s sign-in has to run in Sydney and Melbourne, because payments and deposits can’t start without it. Once it’s live, [OPS-01](../risk/critical-operations.md#ops-01) and [OPS-02](../risk/critical-operations.md#ops-02) rely on AWS too.
- **On the phone:** the contact centre sends a prompt to the app. Without the app, the customer answers questions and can’t do the risky things on that call.
- **Never asked:** staff never ask a customer for a password or a code, and every channel says so.
- **No smartphone, or locked out:** the customer can go to a branch with ID, or ring. Nobody has to have an app.

**The tool:** Amazon Cognito, set up separately for each company. travel-claims already uses it, in code. Buying it for the others still goes through [Approvals](../docs/approvals.md).

**What they keep:** sign-in details, contact choices and activity records. Accounts, policies and claims stay in the main systems ([Data 7](../docs/data.md#7-data-by-system)).

**What leans on it:**

- **Scams ([design](../designs/scams.md)):** the name check, the warning and the hold all show in the app and on the website. The contact centre and branches do the same check, and anyone can report a scam from any of them.
- **Open banking ([design](../designs/sharing.md)):** the yes and the dashboard are in the bank’s app, with this sign-in.
- **Card data ([design](../designs/cards.md)):** the app shows the last four digits only, and a contact centre call never records a full card number.

## What it uses

- **Blueprint:** [Web app](../blueprints/web-app.md), for anything new.
- **Patterns:** [PAT-003](../patterns/pat-003-sign-in.md), and [PAT-010](../patterns/pat-010-two-regions.md) for the sign-in.
- **Standards:** [STD-053](../standards/std-053-accessible.md), [STD-009.1](../standards/std-009-company-isolation.md), [STD-013.2](../standards/std-013-sign-on.md) and [STD-019](../standards/std-019-private.md).

## Trade-offs

- **Main threats:** Stolen passwords, fake messages, and a caller pretending to be a customer. Passkeys and the second check answer these.
- **Simpler option:** A code by text message, which thieves can steal.
- **What can be swapped:** Hard to swap: customers would set up passkeys again ([DEC-34](../decisions/dec-34-customer-signin.md)).
- **Tier and cost:** Critical for the bank’s sign-in, and Important for the rest. Cost not known yet.

## Who owns it

Each system’s business owner, in its file.

## Rules it meets

- [STD-013.2](../standards/std-013-sign-on.md), for how customers sign in
- [STD-009.1](../standards/std-009-company-isolation.md), because each company has its own sign-in
- [OBL-01](../compliance/obligations.md#obl-01), [OBL-11](../compliance/obligations.md#obl-11) and [OBL-27](../compliance/obligations.md#obl-27), for staying up, privacy and access for everyone

## Expected test results

No test has been run. A test should show: a password alone is refused, a new payee asks for a second check, and one company’s sign-in doesn’t work at another.

## Not known yet

- How passkeys and accounts stay the same in Sydney and Melbourne. It’s tested before the bank commits ([DEC-34](../decisions/dec-34-customer-signin.md)).
- Who supplies the contact centre and the member app.

## Source

Read on 24 December 2026: in a [2023 letter](https://www.apra.gov.au/use-of-multi-factor-authentication-mfa) to every company it regulates, APRA said it had seen gaps where customers only get a second check if they opt in, or are let off because they have no mobile. This design closes both.

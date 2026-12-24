# Customer channels

How customers reach each company, and how it knows it’s them. The four systems below are in use. How they sign customers in is a *proposed* design, and that part hasn’t been built, tested or approved by anyone.

![Whichever way a customer comes in, the same check happens before anything risky](../docs/images/channels.svg)

## Design

| Company | Ways in |
| --- | --- |
| Reef Bank | Mobile app, website, contact centre and 150 branches |
| UnderCover | Website for quotes and policies, the travel-claims portal for claims, and contact centre |
| Health Assist | Member app and website, and contact centre |

| System | Business owner | Where it runs | Data class | Recovery tier |
| --- | --- | --- | --- | --- |
| Digital banking, the bank’s app and website | Head of customer operations | The group’s data centres, behind Cloudflare | Restricted | Critical |
| UnderCover website | Head of policy operations | The group’s data centres, behind Cloudflare | Restricted | Important |
| Member app, with its website | Head of member services | Bought as a service, in Australia | Restricted, health | Important |
| Contact centre | Chief information officer, for all three | Bought as a service, in Australia | Restricted, health | Important |

All four are in use. Digital banking is Critical because it’s how most payments start ([OPS-01](../risk/critical-operations.md#ops-01)). The contact centre is one service with a separate area for each company, so nobody at one can see another’s calls.

**Signing in:**

- **One sign-in for each company.** A customer of two companies has two, because the companies are kept apart ([STD-009](../standards/std-009-company-isolation.md)).
- **A passkey first.** The app’s own approval comes next, and a texted code is the last resort. A password by itself is never enough.
- **Check again for the risky things:** paying someone new, a big payment, changing a phone number or address, and sharing data.
- **On the phone:** the contact centre sends a prompt to the app. Without the app, the customer answers questions and can’t do the risky things on that call.
- **Never asked:** staff never ask a customer for a password or a code, and every channel says so.
- **No smartphone, or locked out:** the customer can go to a branch with ID, or ring. Nobody has to have an app.

**The tool:** Amazon Cognito, set up separately for each company. travel-claims already uses it, in code. Buying it for the others still goes through [Approvals](../docs/approvals.md).

**What they keep:** sign-in details, contact choices and activity records. Accounts, policies and claims stay in the main systems ([Data 7](../docs/data.md#7-data-by-system)).

**What leans on it:**

- **Scams ([design](../designs/scams.md)):** the name check, the warning and the hold all show in the app and on the website. The contact centre and branches do the same check, and anyone can report a scam from any of them.
- **Open banking ([design](../designs/sharing.md)):** the yes and the dashboard are in the bank’s app, with this sign-in.
- **Card data ([design](../designs/cards.md)):** the app shows the last four digits only, and a contact centre call never records a full card number.

## Who owns it

Each system’s business owner, in the table above.

## Rules it meets

- [STD-009](../standards/std-009-company-isolation.md), because each company has its own sign-in
- **No standard covers this yet.** [STD-013](../standards/std-013-sign-on.md) is for staff.

## Expected test results

No test has been run. A test should show: a password alone is refused, a new payee asks for a second check, and one company’s sign-in doesn’t work at another.

## Not known yet

- Who supplies the contact centre and the member app.

## Source

Read on 24 December 2026: in a [2023 letter](https://www.apra.gov.au/use-of-multi-factor-authentication-mfa) to every company it regulates, APRA said it had seen gaps where customers only get a second check if they opt in, or are let off because they have no mobile. This design closes both.

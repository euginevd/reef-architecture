# Open banking

How a Reef Bank customer shares their data with another company, such as a budgeting app. It’s the bank’s duty under the Consumer Data Right. All Australian banks have to take part.

## Design

| Part | Design |
| --- | --- |
| Who can ask | Only companies the Australian Competition and Consumer Commission (ACCC) has accredited. The bank checks each one before it answers |
| The way in | One set of interfaces to the national Consumer Data Standards, behind Cloudflare and the central edge. Both sides prove who they are with certificates |
| Consent | The customer is sent to Reef Bank’s own app, signs in there, sees who wants what and for how long, and says yes or no. The bank never asks for a password on the other company’s site |
| What’s shared | Customer details, accounts, up to two years of transactions and regular payments. Only the kinds the customer picked |
| Where it comes from | Core banking, Customer records, Lending, and Payments and cards, read only. The interface has no copy of its own, and the other company never reaches a database ([STD-018.1](../standards/std-018-trusted-access.md)) |
| Dashboard | In the app: who has access, to what, since when and until when, with a button to stop it. Stopping any other way takes effect within 2 business days |
| Joint accounts | Each holder has the dashboard, and any of them can turn sharing off. The bank can skip a notice to the others where it could put someone at risk of harm |
| Business customers | Only people the business has nominated can share |
| Product data | Rates and fees are open to anyone, with no sign-in and no charge |
| Records | Kept for six years. The bank reports to the ACCC twice a year |

- **Recovery tier:** Important, the same as Customer records.
- **Where it runs:** on a bought, hosted product first, in Australia, because the change on 10 May 2027 comes before the landing zone and the API gateway. It moves behind the gateway once that’s in.
- **The app and its sign-in:** in [Customer channels](channels.md).
- **Which product:** not picked. It goes through the [third-party lifecycle](../docs/suppliers.md), so no product is named and it isn’t in [systems/](../systems) yet.
- **The bank only shares.** It doesn’t collect data from other banks, which would need its own accreditation.
- **Not a way round the group’s rules:** UnderCover and Health Assist still go through an approved interface ([PAT-001](../patterns/pat-001-interface.md)).
- **Customer data leaving Australia:** [STD-001](../standards/std-001-residency.md) covers what the bank keeps. What a customer chooses to send out is their call, and the design says so.

## What it uses

- **Blueprint:** [Bought service](../blueprints/bought-service.md) first. Later, [Web app](../blueprints/web-app.md) for the dashboard, and [API service](../blueprints/api-service.md) for the interfaces.
- **Patterns:** [PAT-003](../patterns/pat-003-sign-in.md), [PAT-005](../patterns/pat-005-api-gateway.md) and [PAT-011](../patterns/pat-011-safe-failure.md).
- **Standards:** [STD-001](../standards/std-001-residency.md), [STD-015](../standards/std-015-credentials.md), [STD-018.1](../standards/std-018-trusted-access.md), [STD-019](../standards/std-019-private.md) and [STD-051](../standards/std-051-apis.md).

## Trade-offs

- **Main threats:** A fake company asking, or a customer tricked into saying yes. The accreditation check and the bank’s own app answer these.
- **Simpler option:** Building it, which won’t be ready by 10 May 2027.
- **What can be swapped:** The national standards are the same for every product, so it can be swapped.
- **Tier and cost:** Important. Not costed. The bank has a figure by 28 February 2027.

## Who owns it

Reef Bank’s head of customer operations, with the privacy officer for complaints and corrections.

## Rules it meets

- [OBL-18](../compliance/obligations.md#obl-18), the Consumer Data Right

## Expected test results

No test has been run. A test should show: a company that isn’t accredited is refused, nothing is shared before a yes, and sharing stops when the customer stops it.

## Not known yet

- Which product runs it. It’s picked by 28 February 2027.
- How the bank meets this duty today. Nobody has checked.

## Sources

Read on 24 December 2026: the [ACCC’s guide for banks](https://www.cdr.gov.au/sites/default/files/2025-07/Compliance-guide-for-data-holders-in-the-banking-and-NBL-sectors-published-11-07-2025.pdf), the [privacy regulator’s guide](https://www.oaic.gov.au/consumer-data-right/consumer-data-right-guidance-for-business/privacy-obligations/guide-to-privacy-for-data-holders) and the [Consumer Data Standards](https://consumerdatastandardsaustralia.github.io/standards/), version 1.36.0.

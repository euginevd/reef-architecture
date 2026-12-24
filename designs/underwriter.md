# UnderCover and its underwriter

UnderCover sells the insurance and handles the claims. A larger insurer, the underwriter, carries the risk and pays. It’s made up and has no name.

## Design

| What goes | What’s in it | How often |
| --- | --- | --- |
| Policies sold | Policy number, trip dates, cover and price. No names | Monthly |
| Claims | Claim number, type, amount, stage and result. No names and no medical details | Monthly |
| A claim that’s too big for UnderCover to approve | The claim number only. The assessor reads the rest inside UnderCover’s app | One at a time |
| Bad news | Security incidents, data breaches and complaints that affect the underwriter | When they happen, by the times in the agreement |

- **How:** one interface, from UnderCover to the underwriter only, through the platform’s hub and firewall. Both sides sign in with their own identity, and every message is logged. No email and no spreadsheets.
- **What comes back:** a yes or no on a big claim, and changes to the policy wording.
- **Agreement:** it says what’s shared, who can approve how much, and what happens to the data at the end. The underwriter is on the register as [SUP-08](../risk/service-providers.md#sup-08), and it hasn’t been assessed yet.

**Medical details, decided by the enterprise architect on 24 December 2026:** the underwriter can see them, but only for the one claim it has to decide. Its assessor reads it inside UnderCover’s own app, with a sign-in UnderCover controls. Nothing is sent or copied, and every look is logged. The assessor uses a work laptop the group lends them, because [STD-018.2](../standards/std-018-trusted-access.md) doesn’t let in anyone else’s. The details never leave UnderCover, and the assessor is let in as one named person ([STD-018.1](../standards/std-018-trusted-access.md)). The agreement with the underwriter has to allow it, and the privacy officer signs a [privacy impact assessment](../templates/privacy-impact.md) first ([POL-009.3](../policies/pol-009-privacy.md)). Neither has happened.

## What it uses

- **Blueprint:** [API service](../blueprints/api-service.md).
- **Patterns:** [PAT-004](../patterns/pat-004-zero-trust.md) for the underwriter’s assessor, [PAT-005](../patterns/pat-005-api-gateway.md) and [PAT-011](../patterns/pat-011-safe-failure.md).
- **Standards:** [STD-010](../standards/std-010-interfaces.md), [STD-015](../standards/std-015-credentials.md), [STD-018.1](../standards/std-018-trusted-access.md), [STD-042](../standards/std-042-supplier-risk.md) and [STD-051](../standards/std-051-apis.md).

## Trade-offs

- **Main threats:** The assessor opens claims they don’t need, or the monthly file has a name in it. One claim at a time, and a check on each file, answer these.
- **Simpler option:** Email and spreadsheets, which nobody can control.
- **What can be swapped:** The file and the messages are the group’s own format, so the underwriter can change.
- **Tier and cost:** Important. Cost not known yet.

## Who owns it

UnderCover’s head of claims operations.

## Rules it meets

- [POL-006](../policies/pol-006-service-providers.md), because the underwriter is a supplier too
- [OBL-03](../compliance/obligations.md#obl-03), [OBL-11](../compliance/obligations.md#obl-11) and [OBL-19](../compliance/obligations.md#obl-19), for suppliers, privacy and claims

## Expected test results

No test has been run. A test should show: the monthly file has no names or medical details, and the assessor can open the one claim and nothing else.

## Not known yet

- The amount UnderCover can approve by itself.
- The underwriter’s own deadlines.

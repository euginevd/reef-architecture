# Laptops and phones

What each kind of device can reach, and how that’s checked. The rule is [STD-018.2](../standards/std-018-trusted-access.md), Managed devices.

## Design

| Device | What it can reach |
| --- | --- |
| Work laptop | Everything the person’s job allows, once it passes the check |
| Work phone | Email, Teams and approved apps |
| Someone’s own phone | Email and Teams only, inside a protected work area. No Restricted data, and nothing can be copied out |
| Someone’s own computer | Nothing |
| Shared computer at a branch | The branch’s own apps. Each person still signs in as themselves |
| A contractor’s device | Nothing. They get a work laptop |

How it works:

1. **Set up:** a new laptop is enrolled before anyone signs in, with encryption, a screen lock and only approved software.
2. **Checked every time:** Entra ID asks whether the device is healthy before it lets the person in. An old or unencrypted one is refused.
3. **Watched:** Cortex XDR runs on every laptop and sends its alerts to Sentinel. Purview will stop Restricted files leaving ([STD-006](../standards/std-006-data-loss.md)).
4. **Patched:** by the times in [STD-049](../standards/std-049-vulnerability-management.md).
5. **Lost:** the person reports it straight away ([POL-005](../policies/pol-005-acceptable-use.md)). It’s signed out and wiped within an hour of the report.
6. **Overseas:** a device that leaves Australia can’t open Confidential or Restricted data until it’s back. It’s the same rule as for staff who work there ([landing-zones, decision 0081](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0081-overseas-access.md)).

- **A tool the group doesn’t have yet:** Microsoft Intune, to manage the devices. It works with the Microsoft 365 and Entra ID the group already has. [Technology 7](../docs/technology.md#7-status) has it as one to assess.
- **Developers:** landing-zones has extra rules for coding agents on laptops, in its [delivery spec](https://github.com/euginevd/landing-zones/blob/main/docs/spec/delivery.md#ai-sdlc-guardrails).
- **Stricter for government:** the Australian Signals Directorate’s own example for government lets no personal devices in at all. This is looser on purpose, for phones only.

## What it uses

- **Blueprint:** [Bought service](../blueprints/bought-service.md), for the tool that manages them.
- **Patterns:** [PAT-004](../patterns/pat-004-zero-trust.md).
- **Standards:** [STD-006](../standards/std-006-data-loss.md), [STD-013.1](../standards/std-013-sign-on.md), [STD-018](../standards/std-018-trusted-access.md) and [STD-049](../standards/std-049-vulnerability-management.md).

## Trade-offs

- **Main threats:** A stolen laptop, or malware on one. Encryption, the check at sign-in and Cortex XDR answer these.
- **Simpler option:** A written rule and nothing to check it, which is today.
- **What can be swapped:** Intune can change. The check stays in Entra ID.
- **Tier and cost:** Standard. Not costed. The CISO has a figure by 28 February 2027.

## Who owns it

The chief information security officer (CISO) owns the rule. The head of cloud looks after the tools, and the CISO’s team watches the alerts.

## Rules it meets

- [STD-018.2](../standards/std-018-trusted-access.md), for the devices
- [POL-005](../policies/pol-005-acceptable-use.md), for how people use them
- [OBL-06](../compliance/obligations.md#obl-06), for controls that match the threat

## Expected test results

No test has been run. A test should show: sign-in is refused from a laptop with no encryption, and nobody can open customer records on a home computer.

## Not known yet

- Whether the group takes on Microsoft Intune. It’s only proposed, and it costs money.

## Sources

Read on 24 December 2026: the Australian Signals Directorate’s (ASD’s) [Blueprint for secure cloud](https://blueprint.asd.gov.au/security-and-governance/system-security-plan/enterprise-mobility/) and its [Essentials for enterprise IT](https://www.cyber.gov.au/sites/default/files/2026-10/ASD%20Essentials%20for%20enterprise%20IT.pdf). ASD’s manual has a chapter on mobile devices that wouldn’t open, so it wasn’t checked.

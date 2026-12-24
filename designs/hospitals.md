# Hospitals and Medicare

How Health Assist deals with hospitals and Medicare. In Australia this goes through one hub that Services Australia runs, called ECLIPSE. Hospitals, health funds and Medicare all connect to it, so Health Assist needs one connection and not one for each hospital.

## Design

| What moves | How it goes | How fast |
| --- | --- | --- |
| Is this member covered? | A hospital asks before someone’s admitted. The hub sends basic details first and the rest only once the person is matched. The member system answers with the cover and what the member would pay | While the hospital waits |
| A hospital’s claim | The hub matches the patient, then sends the claim to the health claims system. A person decides it, with health-assist preparing the evidence | Accepted or turned down within 60 days |
| A doctor’s bill for treatment in hospital | It goes through the hub too. Medicare pays its share and Health Assist pays its own | Within the claim |
| Payment | Health Assist pays the hospital and sends a payment advice through the hub, with the same reference as the bank transfer | When it pays |
| Monthly treatment data | Hospitals send it to the fund. Health Assist checks it, then sends it to the health department with the details that identify people taken out | Within 20 weeks of the end of the month |

- **Who’s connected:** only the health claims system and the member system. health-assist reads a claim once it’s in the claims system, and never talks to the hub.
- **Data class:** Restricted, with the health marker. The reply to a hospital has only what it asked for.
- **Medicare:** Health Assist gets Medicare’s answer, never its records.
- **If the hub is down:** claims wait in line. Nobody’s care waits on the check, because the hospital can ring the fund.
- **Bought, not built:** the connection comes with the [health claims system](../systems/health-claims.md), and the vendor looks after it.

## What it uses

- **Blueprint:** [Bought service](../blueprints/bought-service.md). The connection comes with the claims system.
- **Patterns:** [PAT-011](../patterns/pat-011-safe-failure.md).
- **Standards:** [STD-001](../standards/std-001-residency.md), [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-028](../standards/std-028-human-oversight.md) and [STD-042](../standards/std-042-supplier-risk.md).

## Trade-offs

- **Main threats:** A claim for care that didn’t happen, or a member’s details sent to the wrong hospital. Matching and a person’s decision answer these.
- **Simpler option:** One link to each hospital, which means hundreds of them.
- **What can be swapped:** The hub is the only one. The claims system can change behind it.
- **Tier and cost:** Important. The connection is in the claims system’s cost.

## Who owns it

Health Assist’s head of health claims.

## Rules it meets

- [OBL-20](../compliance/obligations.md#obl-20), the Private Health Insurance Act, for claims and treatment data
- [STD-028](../standards/std-028-human-oversight.md), because a person decides every hospital claim

## Expected test results

No test has been run. A test should show: no details go out for someone who isn’t matched, a claim isn’t lost while the hub is down, and each payment adds up to its claims.

## Not known yet

- Which vendor supplies the connection. None is named.

## Sources

Read on 24 December 2026: Services Australia’s [hospital claiming guide](https://www.servicesaustralia.gov.au/sites/default/files/2023-06/eclipse-online-hospital-claiming-user-guide.pdf), which is dated June 2023, its [overview of ECLIPSE](https://www.servicesaustralia.gov.au/education-guide-eclipse-claiming-and-functions), and the health department’s [page on treatment data](https://www.health.gov.au/topics/hospital-care/our-role/hcp-data).

# ASD Essentials

[POL-001](../policies/pol-001-information-security.md) follows the Australian Signals Directorate’s [Essentials for enterprise IT](https://www.cyber.gov.au/sites/default/files/2026-10/ASD%20Essentials%20for%20enterprise%20IT.pdf), from October 2026. It has eight areas, and says to do the outer edge and sign-in first. ASD has a [second one for cloud](https://www.cyber.gov.au/publication/essentials-for-cloud), and nobody has compared the rules with it yet ([the 2027 plan](plan.md)). This is which rules answer each area of the first, and what isn’t there yet:

| Area | What answers it | Not there yet |
| --- | --- | --- |
| Governance and culture | [POL-001](../policies/pol-001-information-security.md), [STD-042](../standards/std-042-supplier-risk.md), [training](testing.md#5-testing) | Suppliers assessed ([GEX-06](../risk/exceptions.md#gex-06)) |
| Visibility and response | [STD-038](../standards/std-038-immutable-logging.md), [STD-040](../standards/std-040-incident-response.md) | Every alert in Sentinel ([GEX-10](../risk/exceptions.md#gex-10)), and someone watching at night |
| Boundary services | [STD-019](../standards/std-019-private.md), [STD-054](../standards/std-054-secure-settings.md) | A check of Cloudflare’s own set-up, by 30 June 2027 |
| Identity services | [STD-013](../standards/std-013-sign-on.md), [STD-015](../standards/std-015-credentials.md) | A check that no old sign-in is left |
| Critical processes and services | [STD-009](../standards/std-009-company-isolation.md), [STD-041](../standards/std-041-immutable-backups.md), [STD-049](../standards/std-049-vulnerability-management.md), [STD-052](../standards/std-052-switch-off.md) | Clean servers to recover on, by 30 September 2027 |
| Privileged environments | [STD-014](../standards/std-014-read-only.md) | Separate, locked-down machines for admin work ([GEX-18](../risk/exceptions.md#gex-18)) |
| Business systems | [STD-046](../standards/std-046-application-register.md), [STD-054](../standards/std-054-secure-settings.md) | The [live system checks](baseline.md) |
| User devices | [STD-018.2](../standards/std-018-trusted-access.md), [STD-054](../standards/std-054-secure-settings.md) | Managed laptops ([GEX-08](../risk/exceptions.md#gex-08)) |

**On fix times,** it lets each organisation set its own by risk, so ours fit. Its [December 2026 manual](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management), written for government systems, is faster in places: 24 hours when a system is being attacked, or faces the internet and has a known way in, seven days for the other holes that face the internet, and two weeks for the rest.

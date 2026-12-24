# Monitoring

How the group sees trouble, and who acts on it. **Owner:** CISO for security, and head of cloud for health. **Run by:** security operations, and the platform team.

*landing-zones is code only, so nothing here is connected to a live cloud yet.*

![Every alert ends in one place, and a person acts on it](../docs/images/monitoring.svg)

| Tool | Its one job | Where it reaches |
| --- | --- | --- |
| Microsoft Sentinel | Where every security alert ends up | Sign-ins, clouds, firewalls and laptops |
| Wiz | Finds weak spots in the clouds before an attacker does, and ranks them. It’s the group’s cloud-native application protection platform (CNAPP) | All three clouds, and code before it ships |
| Cortex XDR | Watches a machine for an attack, and can cut it off | Servers everywhere, and laptops ([design](../designs/devices.md)) |
| Qualys | Finds missing patches | Servers in the data centres and the clouds |
| Datadog | Shows whether apps are healthy. It isn’t for security | The platform and every app on it |

**How they fit together:** the clouds’ own security services, Cortex XDR and the firewalls send alerts to Sentinel, where a person looks at them. Wiz and Qualys find things to fix before anything goes wrong. Those go to the team that owns the system, as a ServiceNow ticket with a date from [STD-049](../standards/std-049-vulnerability-management.md).

**The security operations centre** ([DEC-31](../decisions/dec-31-own-soc.md)):

- **Weekdays:** a team of eight in the group watches Sentinel and owns every incident.
- **Nights and weekends:** a managed provider watches, and rings the group’s person on call. None is named or picked. It would go through the [third-party lifecycle](../docs/suppliers.md), then on the register ([Risk 7](../risk/service-providers.md#7-service-providers)).
- **In Australia only:** the provider’s people work here, because the security logs are Confidential and nobody overseas can read those ([decision 0081](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0081-overseas-access.md)). Customer data is masked before they see it ([STD-010.3](../standards/std-010-interfaces.md)).

**How fast an alert is picked up**:

| Critical | High | Medium | Low |
| --- | --- | --- | --- |
| 15 minutes | 1 hour | The same day | 2 working days |

| From alert to incident | Who |
| --- | --- |
| 1. An alert lands in Sentinel | Nobody has to do anything |
| 2. Someone checks it. A false alarm is closed with a reason | Whoever is on shift |
| 3. A real one becomes an incident in ServiceNow, with a severity | Whoever is on shift |
| 4. Contain it first, and copy the evidence | Security operations leads, with the platform team |
| 5. Decide whether a regulator has to know, and tell them in time ([Compliance 3](../compliance/deadlines.md#3-deadlines)) | CISO and the company’s risk team |
| 6. Review it within five working days ([STD-040](../standards/std-040-incident-response.md)) | Security operations |

**The review after a serious incident** answers seven questions ([POL-007.8](../policies/pol-007-incident-response.md)). The incident’s lead writes it. The CISO signs it, or the chief risk officer for an outage.

1. **What happened?** A timeline, from the first sign to the all-clear.
2. **Who did it hurt?** Customers, staff and money.
3. **Who was told?** Each notice in [Compliance 3](../compliance/deadlines.md#3-deadlines), with when it was due and when it went.
4. **Why did it happen?** The causes, and not who to blame.
5. **What worked,** and what got in the way?
6. **What gets fixed?** Each fix has an owner and a date.
7. **Which rules change?** Any policy, standard, risk or plan this shows is wrong.

- **A project gets:** alerts, health dashboards and scanning from its first day.
- **Rules:** [STD-010.3](../standards/std-010-interfaces.md), [STD-038](../standards/std-038-immutable-logging.md), [STD-040](../standards/std-040-incident-response.md) and [STD-049](../standards/std-049-vulnerability-management.md).
- **Detail:** [spec/tooling 3](https://github.com/euginevd/landing-zones/blob/main/docs/spec/tooling.md#3-security) and [runbooks/incident-response](https://github.com/euginevd/landing-zones/blob/main/docs/runbooks/incident-response.md) in landing-zones.
- **Not there yet:** Wiz is still to be switched on, and alerts from AWS and Microsoft Defender don’t reach Sentinel ([Assurance 10](../docs/assurance.md#10-foundations)).

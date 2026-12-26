# Monitoring

How the group sees trouble, and who acts on it. **Owner:** CISO for security, and head of cloud for health. **Run by:** security operations, and the platform team.

![Every alert ends in one place, and a person acts on it](../docs/images/monitoring.svg)

| Tool | Its one job | Where it reaches |
| --- | --- | --- |
| Microsoft Sentinel | Where every security alert ends up | Sign-ins, clouds, firewalls, servers, laptops and the bought services |
| Wiz | Finds weak spots in the clouds before an attacker does, and ranks them. It’s the group’s cloud-native application protection platform (CNAPP) | All three clouds, and code before it ships |
| Cortex XDR | Watches a machine for an attack, and can cut it off | Servers everywhere, and laptops ([design](../designs/devices.md)) |
| Qualys | Finds missing patches | Servers in the data centres and the clouds |
| Datadog | Shows whether apps are healthy. It isn’t for security | The platform and every app on it |

**How they fit together:** the clouds’ own security services, Cortex XDR and the firewalls send alerts to Sentinel, where a person looks at them. Wiz and Qualys find things to fix before anything goes wrong. Those go to the team that owns the system, as a ServiceNow ticket with a date from [STD-049](../standards/std-049-vulnerability-management.md).

**What Sentinel has to catch.** Each one gets a rule, and is set off on purpose twice a year. None has been built or tried yet.

| What | Where it shows |
| --- | --- |
| An emergency account is used | Entra ID, each cloud |
| Someone becomes an admin, or adds one, outside CyberArk | Entra ID, each cloud, CyberArk |
| A sign-in from somewhere impossible, or an old sign-in method | Entra ID |
| Many wrong passwords or takeover signs on customer accounts | Cognito, Cloudflare |
| One person or key reads far more customer records than usual | Each app, storage logs |
| A backup, a log or a lock is turned off or deleted | Commvault, each cloud |
| A change made outside the pipeline | Each cloud |
| One company’s system tries to reach another’s | Firewalls, Illumio |
| Many files change at once, or a known attack tool runs | Cortex XDR |
| A key that locks Restricted data is exported, deleted or used by something new | Thales, each cloud |
| Email is set to forward outside, or an app is given access to mailboxes | Microsoft 365, Entra ID |
| A pipeline, a branch rule or a deploy role is changed | GitHub, each cloud |
| An AI agent asks for a tool or model it isn’t allowed | The AI gateway |

**Email:** nobody has said which tool filters it, or whether faked email is refused ([STD-054.4](../standards/std-054-secure-settings.md)).

**The security operations centre** ([DEC-31](../decisions/dec-31-own-soc.md)):

- **Weekdays:** a team of eight in the group watches Sentinel and owns every incident.
- **Nights and weekends:** a managed provider watches, and rings the group’s person on call. None is picked yet. Until one starts, critical alerts ring someone from the team, on a roster. [The 2027 plan](../compliance/plan.md) has both dates.
- **In Australia only:** the provider’s people work here, because the masked logs are Confidential and nobody overseas can read those ([decision 0081](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0081-overseas-access.md)). Customer data is masked before they see it ([STD-010.3](../standards/std-010-interfaces.md)).

| From alert to incident | Who |
| --- | --- |
| 1. An alert lands in Sentinel | Nobody has to do anything |
| 2. Someone checks it. A false alarm is closed with a reason | Whoever is on shift |
| 3. A real one becomes an incident in ServiceNow, with a [level](../risk/incidents.md#levels) | Whoever is on shift |
| 4. Contain it first, and copy the evidence | Security operations leads, with the platform team |

What happens after that is in [Incidents](../risk/incidents.md): the levels, who leads, who decides what a regulator hears, and the review.

- **A project gets:** alerts, health dashboards and scanning from its first day.
- **Between companies:** the [account check](../designs/account-check.md) is designed to send an alert when either limit on tries is passed.
- **Rules:** [STD-010.3](../standards/std-010-interfaces.md), [STD-038](../standards/std-038-immutable-logging.md), [STD-040](../standards/std-040-incident-response.md), [STD-049](../standards/std-049-vulnerability-management.md) and [STD-054](../standards/std-054-secure-settings.md).
- **Detail:** [spec/tooling 3](https://github.com/euginevd/landing-zones/blob/main/docs/spec/tooling.md#3-security) and [runbooks/incident-response](https://github.com/euginevd/landing-zones/blob/main/docs/runbooks/incident-response.md) in landing-zones.
- **Not there yet:** Wiz is still to be switched on, and alerts from AWS and Microsoft Defender don’t reach Sentinel. Nothing is recorded that scans laptops or network devices ([GEX-21](../risk/exceptions.md#gex-21), [Assurance 10](../docs/assurance.md#10-foundations)).

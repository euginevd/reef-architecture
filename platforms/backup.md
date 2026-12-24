# Backup

A clean copy of everything that matters, that nobody can delete. **Owner:** head of cloud. **Run by:** the platform team.

| Tool | What it does | Where it reaches |
| --- | --- | --- |
| Commvault | Backs up servers and databases, with a locked copy | The data centres and all three clouds |
| Each cloud’s own backup | Covers the cloud services Commvault doesn’t | The clouds |

- **A project gets:** backups that match its recovery tier ([Technology 3](../docs/technology.md#3-recovery-tiers)), with a second copy in Melbourne.
- **After ransomware:** cloud systems come back through a clean account with no link to the old one ([the steps](https://github.com/euginevd/landing-zones/blob/main/docs/runbooks/clean-recovery.md)). Systems from the data centres come back on a separate set of servers in Melbourne that’s normally switched off and shares no sign-in or network with the rest. *Those servers don’t exist yet*, and [the 2027 plan](../compliance/plan.md) has the date.
- **How long that takes:** longer than the recovery tier, which covers losing a region and not an attack. Every copy has to be checked first. The aim is three days for a critical system, and nobody has tested it. That’s past the four hours payments and deposits are allowed ([RISK-09](../risk/risks.md#risk-09)). Payments come back first, and staff make urgent ones by hand until then.
- **How much is lost:** nobody has set how old the clean copy may be. The boards choose that with the time, by 28 February 2027.
- **Practised:** one critical system is restored somewhere clean every year ([Compliance 5](../compliance/testing.md#5-testing)).
- **Rules:** [STD-041](../standards/std-041-immutable-backups.md) and [PRI-008](../principles/pri-008-failure.md).
- **Detail:** [standards/backup](https://github.com/euginevd/landing-zones/blob/main/docs/standards/backup.md) and [standards/resilience](https://github.com/euginevd/landing-zones/blob/main/docs/standards/resilience.md) in landing-zones.

## Bought services

Each supplier keeps its own service running. That doesn’t help if someone deletes the group’s data, or if the supplier does. So the group keeps its own copy. *Designed only ([GEX-15](../risk/exceptions.md#gex-15)).*

| Service | What’s copied | What isn’t | How often |
| --- | --- | --- | --- |
| Microsoft 365 | Mailboxes, SharePoint, OneDrive and Teams | Settings, which are kept as code | Every day |
| ServiceNow | Records and attachments | Its own system tables, unless they’re added | Every day |
| GitHub | Repos, with pull requests | Issues, permissions and secrets, so those need an export of their own | Every day |
| Health Assist’s member system, claims system and app, the contact centre, and the finance and people systems | Records, as an export the supplier sends | Not known. Nobody has asked the suppliers | Every day, if they can |

- **What a daily copy can lose:** up to a day, for data someone deletes or if the supplier is lost. An outage relies on the supplier’s own recovery, which nobody has checked against [the tiers](../docs/technology.md#3-recovery-tiers). Health Assist’s claims are allowed four hours, so [GEX-15](../risk/exceptions.md#gex-15) asks its board to decide.
- **The tool:** Commvault, which says it covers the first three. The rest need an export.
- **Out of the supplier’s reach:** the copies go to a locked vault in a separate AWS account in Sydney, with a second copy in Melbourne. The keys are the group’s, no supplier has a sign-in there, and nobody can shorten the time a copy is kept.
- **Kept for:** 35 days of daily copies, then monthly ones for a year.
- **Tested:** one of each is restored every year, with the date written down.
- **To check first:** whether Commvault covers GitHub when its data stays in Australia, and what it costs.

**Sources,** read on 24 December 2026: Commvault’s pages for [Microsoft 365](https://documentation.commvault.com/saas/backup_and_recovery_for_microsoft_365_apps.html), [ServiceNow](https://documentation.commvault.com/11.46/software/protect_servicenow_data.html) and [GitHub](https://documentation.commvault.com/saas/github.html).

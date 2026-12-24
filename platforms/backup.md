# Backup

A clean copy of everything that matters, that nobody can delete. **Owner:** head of cloud. **Run by:** the platform team.

*landing-zones is code only, so nothing here is connected to a live cloud yet.*

| Tool | What it does | Where it reaches |
| --- | --- | --- |
| Commvault | Backs up servers and databases, with a locked copy | The data centres and all three clouds |
| Each cloud’s own backup | Covers the cloud services Commvault doesn’t | The clouds |

- **A project gets:** backups that match its recovery tier ([Technology 3](../docs/technology.md#3-recovery-tiers)), with a second copy in Melbourne.
- **After ransomware:** critical systems come back in a clean account with no link to the old one.
- **Rules:** [STD-041](../standards/std-041-immutable-backups.md) and [PRI-008](../principles/pri-008-design-for-failure.md).
- **Detail:** [standards/backup](https://github.com/euginevd/landing-zones/blob/main/docs/standards/backup.md) and [standards/resilience](https://github.com/euginevd/landing-zones/blob/main/docs/standards/resilience.md) in landing-zones.
- **Not designed yet:** backup for Microsoft 365, ServiceNow and GitHub, which the group buys as a service.

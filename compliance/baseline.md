# Live systems

Eighteen of the group’s 22 systems are in use today. Nobody has checked them against the group’s rules, so the group can’t say they pass or fail. This is the plan to find out in 2027.

## The eight checks

| Check | Rule | Proof to ask for | Already known |
| --- | --- | --- | --- |
| Sign-in | [STD-013](../standards/std-013-sign-on.md) | Staff use the group’s sign-in with a passkey, and no local accounts are left | Not checked |
| Admin access | [STD-014](../standards/std-014-read-only.md) | Admins go through CyberArk, and access ends by itself | Not checked |
| Logging | [STD-038](../standards/std-038-immutable-logging.md) | An event from it that arrived in Microsoft Sentinel | Not checked |
| Patching | [STD-049](../standards/std-049-vulnerability-management.md) | The last Qualys scan, with nothing past its fix time | Not checked |
| Encryption | [STD-003](../standards/std-003-encrypted-everywhere.md) | Which keys lock it, and who holds them | Not checked |
| Backup | [STD-041](../standards/std-041-immutable-backups.md) | The date of the last restore from a locked copy | Not checked |
| Recovery | [PRI-008](../principles/pri-008-failure.md) | The date of the last test, and the time it took | None is recorded |
| Supplier | [STD-042](../standards/std-042-supplier-risk.md) | A dated assessment, and a rehearsed exit plan if it’s critical | None has been done ([GEX-06](../risk/exceptions.md#gex-06)) |

A yes needs proof with a date. Anything else is a no, and gets a fix or an [exception](../risk/exceptions.md#5-exceptions).

## The order

Critical systems first, then the ones with the most customer data.

| By | Systems | Who asks their owners | Result |
| --- | --- | --- | --- |
| 31 March 2027 | Core banking, Payments and cards, Digital banking and Financial crime systems | Enterprise security architect | Not checked |
| 30 June 2027 | Customer records, Lending, Policy system, Member system, Health claims system and Contact centre | Enterprise security architect | Not checked |
| 31 July 2027 | UnderCover website, Member app, Microsoft 365, ServiceNow and GitHub | Cloud security architect | Not checked |
| 30 September 2027 | Data warehouse, Finance system and People system | Enterprise security architect | Not checked |

The owners are in [systems/](../systems/README.md). The other four systems aren’t live, so the [design reviews](../docs/assurance.md#4-design-reviews) check them. After 2027 every live system is checked once a year.

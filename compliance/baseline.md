# Live systems

Eighteen of the group’s 22 systems are in use today. Nobody has checked them, or the security tools around them, against the group’s rules. So the group can’t say they pass or fail. This is how it finds out in 2027.

## The fifteen checks

| Check | Rule | Proof to ask for | Already known |
| --- | --- | --- | --- |
| Where the data is | [STD-001](../standards/std-001-residency.md) | A written answer on where it’s stored and processed, backups and support staff included | Not checked. [GEX-07](../risk/exceptions.md#gex-07) covers three |
| Kept apart | [STD-009](../standards/std-009-company-isolation.md) and [STD-010](../standards/std-010-interfaces.md) | One company’s staff can’t open another’s records, and every link between two is approved | Not checked |
| Customer sign-in | [STD-013.2](../standards/std-013-sign-on.md) | A password alone is refused, and a new payee needs a second check | Not checked |
| Staff sign-in | [STD-013](../standards/std-013-sign-on.md) | Staff use the group’s sign-in with a passkey, and no local accounts are left | Not checked |
| Admin access | [STD-014](../standards/std-014-read-only.md) | Admins go through CyberArk, and access ends by itself | Not checked |
| Open to the internet | [STD-019](../standards/std-019-private.md) | An outside scan of every address the group owns, with nothing on it that shouldn’t be | Not checked |
| Long-lived keys | [STD-015](../standards/std-015-credentials.md) | A list of every key and password an app uses, and the date each last changed | Not checked |
| Changes | [STD-022](../standards/std-022-change-control.md) | The last three changes, each with a reason and a reviewer | Not checked |
| Settings | [STD-054](../standards/std-054-secure-settings.md) | The last comparison with the approved settings | Not checked |
| Logging | [STD-038](../standards/std-038-immutable-logging.md) | An event from it that arrived in Microsoft Sentinel | Not checked |
| Patching | [STD-049](../standards/std-049-vulnerability-management.md) | The last Qualys scan, with nothing past its fix time | Not checked |
| Encryption | [STD-003](../standards/std-003-encrypted-everywhere.md) | Which keys lock it, and who holds them | Not checked |
| Backup | [STD-041](../standards/std-041-immutable-backups.md) | The date of the last restore from a locked copy | Not checked |
| Recovery | [PRI-008](../principles/pri-008-failure.md) | The date of the last test, and the time it took | None is recorded |
| Supplier | [STD-042](../standards/std-042-supplier-risk.md) | A dated assessment, and a rehearsed exit plan if it’s critical | None has been done ([GEX-06](../risk/exceptions.md#gex-06)) |

**Left for later:** the other must rules, such as test data, how long records are kept and accessibility. Each system’s owner checks those at its yearly check.

A yes needs proof with a date. Anything else is a no, and gets a fix or an [exception](../risk/exceptions.md#5-exceptions).

## The order

What protects the rest comes first, then Critical systems, then the ones with the most customer data.

| By | Systems | Who asks their owners | Result |
| --- | --- | --- | --- |
| 28 February 2027 | The security tools: Entra ID, CyberArk, Thales, the firewalls, Commvault, Sentinel, Cortex XDR and SailPoint | CISO’s team, with internal audit looking on | Not checked |
| 28 February 2027 | Open to the internet only: every address and website the group owns | CISO’s team | Not checked |
| 28 February 2027 | Customer sign-in only: Digital banking, UnderCover website and Member app | Enterprise security architect | Not checked |
| 31 March 2027 | The older cloud accounts, which nobody has counted | Head of cloud | Not counted |
| 31 March 2027 | Whatever UnderCover uses for travel claims today, once it’s named | Enterprise security architect | Not checked |
| 31 March 2027 | Core banking, Payments and cards, Digital banking and Financial crime systems | Enterprise security architect | Not checked |
| 30 June 2027 | The other security tools: Cloudflare, Illumio, Wiz, Qualys, Venafi and Artifactory | Cloud security architect | Not checked |
| 30 June 2027 | Three extra questions for every bought service: can the group hold its own copy ([GEX-15](../risk/exceptions.md#gex-15)) and its own keys ([GEX-20](../risk/exceptions.md#gex-20)), and is any AI switched on inside it | Head of cloud | Not checked |
| 30 June 2027 | Customer records, Lending, Policy system, Member system, Health claims system and Contact centre | Enterprise security architect | Not checked |
| 31 July 2027 | UnderCover website, Member app, Microsoft 365, ServiceNow and GitHub | Cloud security architect | Not checked |
| 30 September 2027 | Data warehouse, Finance system and People system | Enterprise security architect | Not checked |

The owners are in [systems/](../systems/README.md). The other four systems aren’t live, so the [design reviews](../docs/assurance.md#4-design-reviews) check them. After 2027 every live system is checked once a year.

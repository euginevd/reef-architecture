# Data-centre system

![An old system gets the same checks around it, until it moves](../docs/images/data-centre-system.svg)

- **Use it for:** a system that stays in the group’s own data centres for now. Nothing new starts here ([DEC-30](../decisions/dec-30-own-centres.md)).
- **Used by:** [Scams](../designs/scams.md) and [Card data](../designs/cards.md). It also suits the bank’s main systems and UnderCover’s policy system, which nobody has checked against it.
- **Patterns:** [PAT-002](../patterns/pat-002-integration.md), [PAT-004](../patterns/pat-004-zero-trust.md), [PAT-006](../patterns/pat-006-step-wise.md) for leaving, and [PAT-011](../patterns/pat-011-safe-failure.md).
- **Standards:** [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-009](../standards/std-009-company-isolation.md), [STD-013](../standards/std-013-sign-on.md), [STD-014](../standards/std-014-read-only.md), [STD-019](../standards/std-019-private.md), [STD-022](../standards/std-022-change-control.md), [STD-038](../standards/std-038-immutable-logging.md), [STD-041](../standards/std-041-immutable-backups.md), [STD-049](../standards/std-049-vulnerability-management.md), [STD-052](../standards/std-052-switch-off.md) and [STD-054](../standards/std-054-secure-settings.md).
- **Code:** none. The landing zone doesn’t reach here.

| Part | How it’s done here |
| --- | --- |
| Way in | Customers come through Cloudflare, then the data centre’s firewall. Staff use Entra ID, and admins go through CyberArk, which records them |
| Around it | Illumio only lets it talk to the systems it needs |
| Watching | Cortex XDR on every server, and logs to Microsoft Sentinel |
| Holes | Qualys finds them, and they’re fixed in the usual times. One that can’t be patched is walled off, and gets an exception |
| Keys | Held in the Thales modules in the same building |
| Recovery | Sydney runs it and Melbourne stands by. A locked copy sits outside both |
| Sharing | An API or an event, and never its database |
| Change | Reviewed and recorded in ServiceNow. [PRI-006](../principles/pri-006-as-code.md) applies to what’s new: older settings go into code when they’re next changed |

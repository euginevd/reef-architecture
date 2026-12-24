# Critical service

![Losing Sydney doesn’t stop the service](../docs/images/critical-service.svg)

- **Use it for:** a service in the Critical recovery tier, which has to survive losing a whole region.
- **Used by:** new core banking, as each product moves ([Replacing core banking](../designs/core-banking.md)).
- **Patterns:** [PAT-010](../patterns/pat-010-two-regions.md) and [PAT-011](../patterns/pat-011-safe-failure.md).
- **Standards:** [STD-001](../standards/std-001-residency.md), [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-038](../standards/std-038-immutable-logging.md), [STD-040](../standards/std-040-incident-response.md) and [STD-041](../standards/std-041-immutable-backups.md), on top of [Base](base.md).

Payments isn’t one yet. It stays in the group’s own data centres for now ([DEC-30](../decisions/dec-30-own-centres.md)).

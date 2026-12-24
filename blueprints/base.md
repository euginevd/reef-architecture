# Base

![Every app starts with the same base](../docs/images/base.svg)

- **Use it for:** every app. It gives accounts, access, keys, logging, backup and a budget.
- **Used by:** aml-agents, travel-claims, and health-assist once it has accounts.
- **Patterns:** [PAT-012](../patterns/pat-012-secure-pipeline.md).
- **Standards:** [STD-001](../standards/std-001-residency.md), [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-005](../standards/std-005-test-data.md), [STD-007](../standards/std-007-data-retention.md), [STD-009](../standards/std-009-company-isolation.md), [STD-013](../standards/std-013-sign-on.md), [STD-014](../standards/std-014-read-only.md), [STD-015](../standards/std-015-credentials.md), [STD-019](../standards/std-019-private.md), [STD-022](../standards/std-022-change-control.md), [STD-024](../standards/std-024-supply-chain.md), [STD-038](../standards/std-038-immutable-logging.md), [STD-040](../standards/std-040-incident-response.md), [STD-041](../standards/std-041-immutable-backups.md), [STD-042](../standards/std-042-supplier-risk.md), [STD-046](../standards/std-046-application-register.md), [STD-049](../standards/std-049-vulnerability-management.md) and [STD-054](../standards/std-054-secure-settings.md). These are the ones the base helps with, and every other must rule still applies.
- **Code:** [blueprints/base](https://github.com/euginevd/landing-zones/tree/main/blueprints/base) in the landing-zones repo.

Every other blueprint starts from this one, apart from [bought services](bought-service.md) and [data-centre systems](data-centre-system.md), which don’t run on the landing zone.

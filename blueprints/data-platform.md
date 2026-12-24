# Data platform

![The data’s class decides who gets in and where it stays](../docs/images/data.svg)

- **Use it for:** reports and analysis on copies of data, with each company kept apart.
- **Used by:** the warehouse’s replacement, once it’s built ([DEC-28](../decisions/dec-28-data-warehouse.md)).
- **Patterns:** [PAT-007](../patterns/pat-007-data-platform.md), fed by [PAT-002](../patterns/pat-002-integration.md).
- **Standards:** [STD-001](../standards/std-001-residency.md), [STD-005](../standards/std-005-test-data.md), [STD-006](../standards/std-006-data-loss.md), [STD-007](../standards/std-007-data-retention.md) and [STD-010.3](../standards/std-010-interfaces.md), on top of [Base](base.md).
- **Code:** [blueprints/data-platform](https://github.com/euginevd/landing-zones/tree/main/blueprints/data-platform) in the landing-zones repo.

The shared service is in [Data](../platforms/data.md).

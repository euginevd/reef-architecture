# Data

Where reports and analysis run, on copies of data and away from the systems that serve customers. **Owner:** head of cloud. **Run by:** the platform team, with each company’s data owners deciding who sees what.

*Not used yet. landing-zones has the code, tested with mocks, and no data has been loaded.*

- **What it’s made of:** the [data platform blueprint](../blueprints/data-platform.md), on Amazon Web Services, with one area for each company.
- **A project gets:** storage and queries with the data class applied, masking, and a log of every look at Restricted data.
- **First to move:** Reef Bank’s data warehouse, before its support ends on 30 June 2028 ([DEC-28](../decisions/dec-28-data-warehouse.md)).
- **How it works:** [PAT-007](../patterns/pat-007-data-platform.md). Data arrives by event or overnight file, and every table has an owner, a class, a source and a time limit.
- **Rules:** [STD-001](../standards/std-001-residency.md), [STD-006](../standards/std-006-data-loss.md), [STD-007](../standards/std-007-data-retention.md) and [STD-010.3](../standards/std-010-interfaces.md).
- **Detail:** [blueprints/data-platform](https://github.com/euginevd/landing-zones/tree/main/blueprints/data-platform) in landing-zones.
- **Not designed yet:** the tool people build reports with. The move has [a design](../designs/warehouse.md).

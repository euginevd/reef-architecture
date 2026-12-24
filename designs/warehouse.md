# Moving the data warehouse

How Reef Bank’s reports move to the [data platform](../platforms/data.md) before the warehouse’s support ends on 30 June 2028 ([DEC-28](../decisions/dec-28-data-warehouse.md)).

## Design

| Step | What happens | By |
| --- | --- | --- |
| 1. List | Every report, who uses it and the tables behind it. One nobody has opened in a year isn’t moved | 28 February 2027 |
| 2. Set up | The bank’s own area on the platform, with an owner, a class and a time limit for each table | 30 June 2027 |
| 3. First reports | A few with no customer names | 30 September 2027 |
| 4. Reports for regulators | Old and new run side by side for two reporting periods, and the figures have to match | 31 March 2028 |
| 5. The rest | One team at a time | 31 May 2028 |
| 6. Switch off | Access goes, and old data is archived or destroyed ([STD-052](../standards/std-052-switch-off.md)) | 30 June 2028 |

- **Master copies stay put:** core banking and the other systems still own the data ([Data 7](../docs/data.md#7-data-by-system)).
- **If it runs late:** regulators’ reports move first, and the review board hears by 31 December 2027. Paying for more support would take a new decision.

## What it uses

- **Blueprint:** [Data platform](../blueprints/data-platform.md).
- **Patterns:** [PAT-002](../patterns/pat-002-integration.md), [PAT-006](../patterns/pat-006-step-wise.md) and [PAT-007](../patterns/pat-007-data-platform.md).
- **Standards:** [STD-001](../standards/std-001-residency.md), [STD-006](../standards/std-006-data-loss.md), [STD-007](../standards/std-007-data-retention.md), [STD-010.3](../standards/std-010-interfaces.md) and [STD-052](../standards/std-052-switch-off.md).

## Trade-offs

- **Main threats:** a copy of customers’ data left behind, or a wrong figure sent to a regulator. The switch-off and the side-by-side run answer these.
- **Simpler option:** paying for longer support, turned down in [DEC-28](../decisions/dec-28-data-warehouse.md).
- **What can be swapped:** the reporting tool. The tables stay in an open format.
- **Tier and cost:** Standard. Not costed. The head of data has a figure by 28 February 2027.

## Who owns it

Reef Bank’s head of data.

## Rules it meets

- [RISK-10](../risk/risks.md#risk-10), ageing systems, is the risk it answers
- [OBL-11](../compliance/obligations.md#obl-11), because customer details are masked and deleted on time

## Expected test results

No test has been run. A test should show: old and new figures match, and an analyst can’t see a name their job doesn’t need.

## Not known yet

- How many reports there are, and what the reporting tool will be.

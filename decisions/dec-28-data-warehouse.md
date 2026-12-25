# DEC-28: The data warehouse moves to the new platform

- **Number:** DEC-28
- **Owner:** Enterprise architect
- **Status:** Accepted
- **Signed by:** Eugine, by asking for it on 24 December 2026. A coding agent merged the pull request that adds this record
- **Good until:** A new decision replaces it

## Decision

The bank’s data warehouse moves to the new data platform before its support ends on 30 June 2028. Support isn’t extended ([PAT-007](../patterns/pat-007-data-platform.md), [Data](../platforms/data.md)).

## Rationale

It’s the first big system to run out of support, and the group already has a blueprint for what replaces it.

## Alternatives

- **Extending support:** more money for a system that still has to go.
- **Buying another warehouse for the data centres:** it moves away from the main cloud.

## Implications

Eighteen months is tight. If it slips, the bank runs an unsupported system or pays for more time ([RISK-10](../risk/risks.md#risk-10)).

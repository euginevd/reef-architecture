# DEC-26: One API gateway for the whole group

- **Number:** DEC-26
- **Owner:** Enterprise architect
- **Status:** Accepted
- **Signed by:** Eugine, by asking for it on 24 December 2026. A coding agent merged the pull request that adds this record
- **Good until:** A new decision replaces it

## Decision

One gateway service for every API in the group, Amazon API Gateway, with a separate area for each company ([PAT-005](../patterns/pat-005-api-gateway.md)).

## Rationale

One place to check, limit, log and switch off a call. A gateway for each team would mean many sets of rules to keep the same.

## Alternatives

- **A gateway for each company:** three to run and pay for, with the same rules in each.
- **No gateway:** every team writes its own checks.

## Implications

If the service fails, many APIs stop together, so its design has to say how each company’s area is kept apart and recovers.

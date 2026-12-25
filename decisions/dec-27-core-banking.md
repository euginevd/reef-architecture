# DEC-27: Core banking replaced step by step

- **Number:** DEC-27
- **Owner:** Enterprise architect
- **Status:** Accepted
- **Signed by:** Eugine, by asking for it on 24 December 2026. A coding agent merged the pull request that adds this record
- **Good until:** A new decision replaces it

## Decision

Core banking is replaced one product at a time, with the old and new systems side by side, and the old one off by June 2031 ([PAT-006](../patterns/pat-006-step-wise.md), [the design](../designs/core-banking.md)).

## Rationale

Its support ends on 30 June 2031. A problem on the way touches one product and a few customers, and can be undone.

## Alternatives

- **One big weekend:** quicker, with no way back if it goes wrong.
- **Paying for longer support:** it buys time and fixes nothing.

## Implications

Two systems to run and match for years, which costs more until the old one is off.

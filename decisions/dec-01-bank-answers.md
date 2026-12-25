# DEC-01: The bank answers yes or no

- **Number:** DEC-01
- **Owner:** The bank’s system owner
- **Status:** Draft
- **Signed by:** Nobody yet. The review board’s chair signs it
- **Good until:** A new decision replaces it

*Example only. No review board has met, so this is still a draft.*

This is what an architecture decision record (ADR) looks like, using the account check in [Account check](../designs/account-check.md).

## Decision

A check where the bank answers yes or no.

## Rationale

It meets the need and moves the least data between companies.

## Alternatives

- **A copy of the bank’s database:** it puts every bank customer’s details in a second company, and it’s soon out of date.
- **The banks’ own name check:** it says whether a name matches an account, which may be all UnderCover needs. Nobody has compared it yet, so that comes first ([PRI-003](../principles/pri-003-buy-first.md)). If it does the job, this isn’t built.
- **Direct access to the database:** UnderCover could see far more than the answer it needs.
- **Doing nothing:** staff keep checking accounts by hand.

## Implications

The bank has one more service to run, and someone could use it to guess account numbers.

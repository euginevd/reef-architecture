# DEC-34: Customers sign in with Amazon Cognito

- **Number:** DEC-34
- **Owner:** Enterprise security architect
- **Status:** Accepted
- **Signed by:** Eugine, by choosing it on 24 December 2026. The reasons below are still proposed. A coding agent wrote this record
- **Good until:** A new decision replaces it

[DEC-33](dec-33-aws-reasons.md) picked Cognito along with the main cloud. It’s the hardest part to leave, and payments and deposits would rely on it, so it gets a decision of its own.

## Decision

Amazon Cognito, set up separately for each company ([PAT-003](../patterns/pat-003-sign-in.md)). travel-claims carries on with it. The bank doesn’t commit until a test shows that sign-in survives losing a region.

## Rationale

It’s built into the main cloud, it does passkeys, and there’s no extra supplier to check.

## Alternatives

- **Microsoft’s customer sign-in:** the group already relies on Microsoft for staff, so one failure would stop both.
- **A specialist product:** built to run anywhere, and another critical supplier to pay for and leave. It comes back first if the test fails.

## Implications

- **Leaving is hard:** customers would set up their passkeys again. Keeping each company’s sign-in address as its own, and not Amazon’s, makes that easier.
- **Two regions:** nobody has shown how passkeys and accounts stay the same in Sydney and Melbourne.

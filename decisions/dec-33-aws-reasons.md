# DEC-33: AWS stays the main cloud, for corrected reasons

- **Number:** DEC-33
- **Owner:** Enterprise architect
- **Status:** Accepted
- **Signed by:** Eugine, by asking for AWS as the main cloud on 24 December 2026. The reasons below are still proposed. A coding agent merged the pull request that adds this record
- **Good until:** A new decision replaces it

## Decision

Amazon Web Services (AWS) is the main cloud. New work goes there unless it needs something only Azure or Google Cloud has. The choice is the same as in [DEC-32](closed.md#dec-32), which gave a wrong reason: that most of the group’s work already runs there. Nothing runs on the landing zone yet.

## Rationale

- The code for aml-agents and travel-claims is written for it, and its approved Claude models are processed in Sydney and Melbourne.
- One main cloud means fewer skills to hire and fewer designs to keep safe.
- Its own API gateway, event service and customer sign-in come built in, so there’s nothing extra to buy or run. That’s why the group uses Amazon API Gateway and EventBridge. Amazon Cognito, for customer sign-in, has its own decision ([DEC-34](dec-34-customer-signin.md)).

## Alternatives

- **Spreading work evenly:** every control built and tested three times over.
- **One cloud only:** the group already relies on Microsoft for sign-in and security monitoring.
- **A separate product for events or customer sign-in:** another supplier to check and leave, for no clear gain.

## Implications

More depends on one supplier, so its exit plan matters most ([SUP-01](../risk/service-providers.md#sup-01)). Customer sign-in is the hardest part to move, because people would have to set up their passkeys again.

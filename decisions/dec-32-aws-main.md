# DEC-32: AWS is the main cloud

- **Number:** DEC-32
- **Owner:** Enterprise architect
- **Status:** Replaced
- **Signed by:** Eugine, by asking for it on 24 December 2026. A coding agent merged the pull request that adds this record
- **Good until:** Replaced by [DEC-33](dec-33-aws-reasons.md) on 24 December 2026, which corrects its reasons

## We chose

Amazon Web Services (AWS) is the main cloud. New work goes there unless it needs something only Azure or Google Cloud has.

## Why

Most of the group’s work already runs there, and one main cloud means fewer skills to hire and fewer designs to keep safe.

## Turned down

- **Spreading work evenly:** every control built and tested three times over.
- **One cloud only:** the group already relies on Microsoft for sign-in and security monitoring.

## Downside

More depends on one supplier, so its exit plan matters most ([SUP-01](../risk/service-providers.md#sup-01)).

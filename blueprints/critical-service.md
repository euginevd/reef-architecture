# Critical service

![Losing Sydney doesn’t stop the service](../docs/images/critical-service.svg)

- **Use it for:** a service in the Critical recovery tier, which has to survive losing a whole region.
- **Used by:** new core banking, as each product moves ([Replacing core banking](../designs/core-banking.md)), and new payments ([Replacing Payments and cards](../designs/payments.md)).
- **Patterns:** [PAT-010](../patterns/pat-010-two-regions.md) and [PAT-011](../patterns/pat-011-safe-failure.md).
- **Standards:** the same as [Base](base.md).
- **Code:** none yet.

Payments isn’t one yet. It stays in the group’s own data centres for now ([DEC-30](../decisions/dec-30-own-centres.md)).

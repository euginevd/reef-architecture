# Bought service

![The supplier runs it, and the group keeps the way in, the logs and the way out](../docs/images/bought-service.svg)

- **Use it for:** software a supplier runs for the group, often called software as a service (SaaS).
- **Used by:** [Back office](../designs/office.md), [Hospitals and Medicare](../designs/hospitals.md), [Laptops and phones](../designs/devices.md), and [Open banking](../designs/sharing.md) at first. It also suits the contact centre and Health Assist’s systems, which nobody has checked against it.
- **Patterns:** [PAT-004](../patterns/pat-004-zero-trust.md) for staff, [PAT-003](../patterns/pat-003-sign-in.md) for customers, [PAT-002](../patterns/pat-002-integration.md) for what it shares and [PAT-011](../patterns/pat-011-safe-failure.md).
- **Standards:** [STD-001](../standards/std-001-residency.md), [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-013](../standards/std-013-sign-on.md), [STD-014](../standards/std-014-read-only.md), [STD-015](../standards/std-015-credentials.md), [STD-038](../standards/std-038-immutable-logging.md), [STD-041](../standards/std-041-immutable-backups.md), [STD-042](../standards/std-042-supplier-risk.md), [STD-046](../standards/std-046-application-register.md) and [STD-054](../standards/std-054-secure-settings.md).
- **Code:** none. The supplier builds it, and the group sets it up.

What the group has to have before it’s used:

| Part | What to ask for |
| --- | --- |
| Way in | Staff sign in with Microsoft Entra ID, and local accounts are off. SailPoint adds and removes people |
| Admins | A few named ones, whose access ends by itself |
| Logs | Sent to Microsoft Sentinel, sign-ins and admin changes at least |
| Data | Stored and processed in Australia, support staff included, and never used to train AI |
| Keys | The group’s own for Restricted data. If the supplier can’t, that’s an exception |
| Backup | A copy the supplier can’t reach ([Backup](../platforms/backup.md)) |
| Links | Through an API or a daily file with a count, and never a shared password |
| Supplier | A [risk assessment](../templates/supplier.md), 24-hour notice of an incident, and the right to audit |
| Way out | How the data comes back, in what format, and a date when that was tried |

[PRI-006](../principles/pri-006-as-code.md) still applies: settings are kept as code where the product allows it. Where it doesn’t, they’re written down and compared every month ([STD-054.3](../standards/std-054-secure-settings.md)).

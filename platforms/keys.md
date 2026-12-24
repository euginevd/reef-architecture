# Keys

What locks the group’s data, and what stops it walking out. **Owner:** CISO. **Run by:** security engineering.

*landing-zones is code only, so nothing here is connected to a live cloud yet.*

| Tool | What it does | Where it reaches |
| --- | --- | --- |
| Thales | Hardware that holds the group’s root keys, with a separate area for each company | The data centres, and Restricted data in all three clouds |
| Venafi | Keeps a list of every certificate and renews it before it runs out | The data centres and all three clouds |
| Microsoft Purview | Labels documents and email with the group’s data classes, and stops Restricted ones leaving | Microsoft 365, laptops and Azure. Wiz finds sensitive data in the other two clouds |

- **A project gets:** its own keys by data class, and certificates that renew themselves.
- **Rules:** [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-004](../standards/std-004-group-held-encryption-keys.md), [STD-006](../standards/std-006-data-loss-prevention.md) and [STD-045](../standards/std-045-post-quantum-in-time.md).
- **Detail:** [standards/keys-and-secrets](https://github.com/euginevd/landing-zones/blob/main/docs/standards/keys-and-secrets.md) in landing-zones, and [Technology 8](../docs/technology.md#8-cryptography) for the move to new cryptography. For Purview there’s only a decision, [0064](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0064-dlp.md), and no design.
- **Not designed yet:** Purview’s own rules, meaning what each label does and who handles a blocked file.

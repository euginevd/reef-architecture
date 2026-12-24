# Identity

Who someone is, what they can reach and when it stops. It covers all staff, everywhere they work. **Owner:** CISO. **Run by:** the identity team.

*landing-zones is code only, so nothing here is connected to a live cloud yet.*

| Tool | What it does | Where it reaches |
| --- | --- | --- |
| Microsoft Entra ID | The one sign-in for staff, with a passkey | Laptops, Microsoft 365, ServiceNow, GitHub and all three clouds |
| SailPoint | Gives access when a manager approves it, checks it every quarter, and takes it away when someone leaves. It follows the HR system | Every group in Entra ID, so everything behind it |
| CyberArk | Lets admins onto servers and records what they do. It also holds the passwords that apps use | Servers in the data centres and the clouds |

Microsoft Intune, to manage laptops and phones, isn’t there yet ([Laptops and phones](../designs/devices.md)).

- **Joining, moving and leaving:** it starts in the people system ([Back office](../designs/office.md)).
- **A project gets:** groups for its team, a sign-in for its app, and an identity for each app and AI agent with no stored password.
- **When it breaks:** emergency accounts that need neither Entra ID nor CyberArk, with their keys kept in two safes.
- **Rules:** [STD-013](../standards/std-013-sign-on.md), [STD-014](../standards/std-014-read-only.md), [STD-015](../standards/std-015-credentials.md) and [STD-018](../standards/std-018-trusted-access.md). [PAT-004](../patterns/pat-004-zero-trust.md) shows how they fit together.
- **Detail:** [spec/identity](https://github.com/euginevd/landing-zones/blob/main/docs/spec/identity.md) and [spec/tooling 4](https://github.com/euginevd/landing-zones/blob/main/docs/spec/tooling.md#4-access) in landing-zones.
- **Customers:** this page is staff only. Customers sign in with Amazon Cognito, and [PAT-003](../patterns/pat-003-sign-in.md) says how.

---
id: PAT-003
name: Customer sign-in
owner: Chief information security officer
type: pattern
strength: must
---

How a customer proves who they are, on any channel.

1. Each company has its own sign-in, and never sees another’s.
2. A passkey comes first. The app’s own approval is next, and a texted code is the last resort. A password alone is never enough.
3. Anything risky gets a second check: paying someone new, a big payment, changing a phone number or address, and sharing data.
4. Getting back in is as strict as getting in. A new device or a reset holds the risky things until the customer is checked again.
5. The app gets a short-lived token from its company’s sign-in service, and never sees a password.
6. Repeated failures and odd sign-ins slow down, then lock, and send an alert to security.

[Customer channels](../designs/channels.md) says how each company uses it.

Meets: [STD-009.1](../standards/std-009-company-isolation.md), [STD-013.2](../standards/std-013-sign-on.md) and [STD-015](../standards/std-015-credentials.md).

Why: most stolen money starts with a stolen sign-in.  
Passes: a customer signs in with a passkey, and paying someone new asks them again.  
Fails: a call centre resets a password after two easy questions, and money goes out an hour later.

---
id: PAT-004
name: Zero trust access for staff
owner: Chief information security officer
type: pattern
strength: must
---

Being on the office network earns nothing. Each time a person opens a work system:

1. **Who:** the group’s sign-in checks them, with a passkey.
2. **What on:** the device is managed, encrypted and up to date.
3. **To what:** they reach that one system, and not the network around it.
4. **How long:** access fits the job and ends with it. Admin access is asked for, approved, recorded and short.
5. **Still them:** it’s checked again when something changes, such as the device, the place or the risk.

Contractors and suppliers go the same way, with a sponsor and an end date. [Laptops and phones](../designs/devices.md) has the device side.

Meets: [STD-013.1](../standards/std-013-sign-on.md), [STD-014](../standards/std-014-read-only.md), [STD-018](../standards/std-018-trusted-access.md) and [STD-038](../standards/std-038-immutable-logging.md).

Why: a stolen password or laptop, by itself, gets nobody in.  
Passes: a finance officer on a healthy laptop opens the finance system and nothing else.  
Fails: anyone on the office Wi-Fi can reach the servers.

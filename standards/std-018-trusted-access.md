---
id: STD-018
name: Trusted networks and devices
owner: Chief information security officer
type: standard
strength: must
---

1. **Trusted access only (must):** only the group’s own identities and networks reach customer data. A customer reaches their own through the group’s apps.
2. **Managed devices (must):** only a device the group manages, or a protected work app on someone’s own phone, reaches work systems. It’s encrypted, up to date, and can be wiped.

Why: a stolen key is no use from outside, and a lost or infected device isn’t a way in.  
Passes: storage refuses an identity from outside the group, and sign-in is refused from a laptop with no encryption.  
Fails: a supplier’s account can read the storage, or someone opens customer records on a home computer.

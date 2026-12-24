---
id: STD-013
name: Sign-in
owner: Chief information security officer
type: standard
strength: must
---

1. **Staff (must):** they use the group’s one sign-in, with a passkey.
2. **Customers (must):** a passkey comes first, and a password alone is never enough. Anything risky, such as paying someone new, needs a second check. Each company has its own sign-in. [PAT-003](../patterns/pat-003-sign-in.md) shows how.

Why: one switch removes a leaver’s access, and a stolen password doesn’t open a customer’s account.  
Passes: the app has no staff passwords of its own, and a customer’s new payee asks for a second check.  
Fails: the app keeps its own staff passwords, or a customer gets in with a password alone.

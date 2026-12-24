---
id: STD-038
name: Logging and monitoring
owner: Chief information security officer
type: standard
strength: must
---

1. **Locked logs (must):** security logs are on from an account’s first minute, locked, and kept for seven years ([Data 2](../docs/data.md#2-retention)).
2. **Central monitoring (must):** all security alerts meet in one place, where the security team works.

Why: nobody can hide what they did, and an alert nobody sees is no use.  
Passes: turning a log off is refused, and the app’s alerts reach Microsoft Sentinel.  
Fails: logs are kept for 90 days, or alerts go to one engineer’s inbox.

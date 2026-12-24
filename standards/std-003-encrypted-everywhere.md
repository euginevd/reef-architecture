---
id: STD-003
name: Encryption and keys
owner: Chief information security officer
type: standard
strength: must
---

1. **Encrypted everywhere (must):** data is encrypted wherever it’s stored or sent.
2. **Group-held keys (must):** Restricted data uses keys the group holds, with a separate area for each company, so one can be cut off alone.
3. **Quantum-safe in time (must):** each system changes its key exchange and its signing by the group’s dates ([Roadmap 3](../docs/roadmap.md#3-fixed-dates)).

Why: stolen data can’t be read, now or once quantum computers exist, and access can be cut off without asking a provider.  
Passes: every connection is encrypted, the claims database uses a key in UnderCover’s own area, and the design says how and when its algorithms change.  
Fails: two services talk over plain HTTP, the database uses the cloud provider’s default key, or the algorithm can’t be changed.

---
id: STD-030
name: Data minimisation
owner: Chief risk officer
type: standard
strength: must
---

Each step sees only what it needs, and Restricted data never trains a model.

Why: what a model never sees, it can’t leak.  
Passes: the summary step gets the claim, not the whole customer file.  
Fails: every step gets the full customer record.

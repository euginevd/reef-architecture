---
id: STD-021
name: Environment separation
owner: Chief information security officer
type: standard
strength: must
---

Prod and nonprod never talk to each other.

Why: a weaker test system can’t be a way into prod.  
Passes: test uses its own copy of every service.  
Fails: a test app reads a prod database.

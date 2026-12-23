---
id: STD-046
name: Application register
owner: Architecture review board
type: standard
strength: must
---

Every app has a record in ServiceNow, with its owner and a four-letter code that’s never reused, and everything it runs carries the platform’s required tags.

Why: someone answers for every system.  
Passes: the code on the design matches its record and its tags.  
Fails: a database runs, and nobody can say whose it is.

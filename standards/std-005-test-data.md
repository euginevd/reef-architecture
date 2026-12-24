---
id: STD-005
name: No real data in testing
owner: Chief information security officer
type: standard
strength: must
---

Dev uses synthetic data, and test uses masked copies. Evaluation sets outside prod are synthetic or masked.

Why: more people can see a test system than prod.  
Passes: test runs on last month’s claims with names and numbers masked.  
Fails: a copy of the prod database is loaded into dev.

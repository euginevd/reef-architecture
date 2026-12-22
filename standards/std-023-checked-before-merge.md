---
id: STD-023
name: Checked before merge
owner: Chief information security officer
type: standard
strength: must
---

A leaked secret or a high-severity finding blocks the change.

Why: it’s cheapest to fix before it ships.  
Passes: a pull request with a key in it can’t be merged.  
Fails: scans run, and people can merge past them.

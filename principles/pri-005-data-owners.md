---
id: PRI-005
name: Business owns its data
owner: Architecture review board
type: principle
strength: must
---

Every data set has an owner, a company and a class.

It passes when every data set has an owner, a company and a class.

Why: nobody can protect data that nobody owns.  
For a project: name all three before any data is loaded ([Data 1](../docs/data.md#1-classes)).  
Passes: the claims data names all three.  
Fails: a table called “misc” has no owner.

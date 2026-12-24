---
id: PRI-010
name: Design for change
owner: Architecture review board
type: principle
strength: must
---

Any part can be replaced without a rebuild.

It passes when each main part sits behind an interface, and the design says how it would be swapped.

Why: suppliers, models and laws all change faster than systems do.  
For a project: keep business rules out of the product, and name the parts most likely to change.  
Passes: the AI model can change with a setting and a new round of tests.  
Fails: every other system reads the product’s own database.

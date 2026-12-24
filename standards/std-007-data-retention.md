---
id: STD-007
name: Keeping data
owner: Chief information security officer
type: standard
strength: must
---

1. **Retention (must):** each app says how long it keeps its business records and AI data. When a source record is deleted, its embeddings go too.
2. **Short agent memory (must):** an agent’s memory is short-term by default and never shared between teams, and one customer’s can be cleared.
3. **Quality (should):** each data set has named checks, and its owner sees what fails.

Why: data that’s gone can’t leak, and one case can’t spill into another.  
Passes: closed claims have a set number of years, their embeddings go with them, and agent memory ends with the case.  
Fails: a deleted customer’s notes can still be found by search, or two teams’ agents read the same memory store.

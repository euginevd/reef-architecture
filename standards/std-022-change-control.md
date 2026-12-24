---
id: STD-022
name: Change control
owner: Chief information security officer
type: standard
strength: must
---

1. **Reviewed (must):** every change has a reason, is reviewed by a person and is made by the pipeline. Prod needs a second reviewer.
2. **Checked before merge (must):** a leaked secret or a high-severity finding blocks the change.
3. **Coding agents never merge (must):** they open pull requests and never merge them. They use the group’s sign-in, use approved tools only and have their sessions logged.

Why: a person answers for every change, and it can be explained, repeated and undone.  
Passes: a prod change shows its issue, two reviewers and a pipeline run, and a pull request with a key in it can’t be merged.  
Fails: one person merges their own prod change, people can merge past the scans, or an agent merges its own pull request.

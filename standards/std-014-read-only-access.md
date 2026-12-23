---
id: STD-014
name: Read-only access
owner: Chief information security officer
type: standard
strength: must
---

People have read-only access to the cloud outside Sandbox. Changes go through the pipeline.

Why: a stolen login can’t change anything.  
Passes: an engineer reads a setting in prod, and changes it in Git.  
Fails: an engineer changes a prod setting in the console.

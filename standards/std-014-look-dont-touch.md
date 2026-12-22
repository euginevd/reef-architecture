---
id: STD-014
name: Look, don’t touch
owner: Chief information security officer
type: standard
strength: must
---

People have read-only access to the cloud outside Sandbox. Changes go through the pipeline.

Why: a stolen login can’t change anything.  
Passes: an engineer reads a setting in prod, and changes it in Git.  
Fails: an engineer changes a prod setting in the console.

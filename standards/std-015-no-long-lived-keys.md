---
id: STD-015
name: No long-lived keys
owner: Chief information security officer
type: standard
strength: must
---

Apps, pipelines and AI agents use short-lived credentials.

Why: a leaked one is soon useless.  
Passes: the pipeline signs in with a token that lasts minutes.  
Fails: an access key sits in the app’s settings.

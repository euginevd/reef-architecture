---
id: STD-015
name: No long-lived keys
owner: Chief information security officer
type: standard
strength: must
---

Apps, pipelines and AI agents use short-lived credentials. If a supplier only offers a long-lived key, it’s kept in the group’s secrets store, changed on a schedule and listed as an exception.

Why: a leaked one is soon useless.  
Passes: the pipeline signs in with a token that lasts minutes.  
Fails: an access key sits in the app’s settings.

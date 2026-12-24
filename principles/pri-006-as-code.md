---
id: PRI-006
name: Everything as code
owner: Architecture review board
type: principle
strength: must
---

Infrastructure, policy and settings live in Git and deploy through pipelines.

It passes when the pipeline made every change outside Sandbox.

Why: every change can be reviewed, repeated and undone.  
For a project: no changes by hand outside Sandbox.  
Passes: the network is a file in Git, and the pipeline built it.  
Fails: someone set up the network by hand in test.

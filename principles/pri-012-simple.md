---
id: PRI-012
name: Keep it simple
owner: Architecture review board
type: principle
strength: must
---

The simplest design that meets the need wins.

It passes when the record names the simpler option that was looked at, and what it couldn’t do.

Why: every extra part has to be secured, run and paid for.  
For a project: start with the fewest parts, and give a reason for each one you add.  
Passes: one service and one database, because the load is small.  
Fails: five services and three databases for a form.

---
id: PRI-002
name: Cloud first
owner: Architecture review board
type: principle
strength: must
---

New work goes through the landing zone, unless data or latency rules say otherwise.

It passes when it runs on the landing zone, or its record names the data or latency rule that stops it.

Why: one set of controls covers every company.  
For a project: say why if it has to run somewhere else.  
Passes: the app runs in Sydney on the landing zone.  
Fails: a new app goes into the data centre, with no reason given.

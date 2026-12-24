---
id: PRI-001
name: Secure by default
owner: Architecture review board
type: principle
strength: must
---

Controls are on from the start. New work goes on the landing zone, unless a data or latency rule says otherwise.

It passes when it runs in a vended account, with every guardrail on or an exception that’s in date, or its record names the rule that keeps it off the landing zone.

Why: adding controls later costs more and leaves a gap.  
For a project: start in a vended account, and ask for an exception if a control gets in the way.  
Passes: the account came from the landing zone, with all its guardrails on.  
Fails: the team set up its own account and plans to add logging later.

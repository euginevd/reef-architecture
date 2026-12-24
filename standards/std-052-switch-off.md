---
id: STD-052
name: Old systems switched off
owner: Architecture review board
type: standard
strength: must
---

When a system is replaced, the old one has an owner and a switch-off date before the new one goes live. By that date its access is removed, and its data is moved, archived or destroyed.

Why: two systems cost twice as much, and an old one nobody watches is an easy way in.  
Passes: the design for the new system names the day the old one goes off, and who does it.  
Fails: the old system stays on “just in case”, with no date.

---
id: STD-020
name: Central ingress and egress
owner: Chief information security officer
type: standard
strength: must
---

Traffic to and from the internet uses one way in and one way out, and both are inspected.

Why: there’s one place to watch and to block.  
Passes: calls to a supplier leave through the firewall.  
Fails: the app opens its own route to the internet.

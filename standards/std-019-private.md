---
id: STD-019
name: Private by default, one way in and out
owner: Chief information security officer
type: standard
strength: must
---

1. **Private by default (must):** no storage is public, and no app has a public address of its own.
2. **Central ingress and egress (must):** traffic to and from the internet uses one way in and one way out, and both are inspected.

Why: an attacker can’t reach what isn’t exposed, and there’s one place to watch and to block.  
Passes: customers reach the app through the central edge, and calls to a supplier leave through the firewall.  
Fails: the app’s server has a public address, or the app opens its own route to the internet.

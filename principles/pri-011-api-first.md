---
id: PRI-011
name: API first
owner: Architecture review board
type: principle
strength: must
---

Systems share what they do through clear, versioned application programming interfaces (APIs).

It passes when everything another system needs is on an API or an event with an owner and a version, and [PAT-002](../patterns/pat-002-integration.md) says which to use.

Why: a system can change inside without breaking the ones around it.  
For a project: agree the interface before the build, and publish it in the catalogue.  
Passes: the app asks for a balance through version 1 of the accounts API.  
Fails: one system copies tables out of another.

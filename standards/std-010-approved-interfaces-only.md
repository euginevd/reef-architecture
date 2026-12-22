---
id: STD-010
name: Approved interfaces only
owner: Chief information security officer
type: standard
strength: must
---

One company gets data from another only through an approved, recorded interface, with an owner and a yearly review ([PAT-001](../patterns/pat-001-share-through-one-approved-interface.md)).

Why: they’re separate legal companies, and someone has to answer for each share.  
Passes: the account check returns yes or no through the hub.  
Fails: UnderCover reads the bank’s database directly.

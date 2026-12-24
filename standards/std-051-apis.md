---
id: STD-051
name: Every API has an owner
owner: Architecture review board
type: standard
strength: must
---

Every application programming interface (API) has a named owner, a version and documentation. A change that breaks its users is a new version, and the old one has an end date they’re told about ([PAT-005](../patterns/pat-005-api-gateway.md)).

Why: other systems rely on it, so someone has to answer for it and changes can’t come as a surprise.  
Passes: the catalogue shows its owner, version 2 and its documentation, and version 1 has an end date.  
Fails: a team changes a field, and two other systems break.

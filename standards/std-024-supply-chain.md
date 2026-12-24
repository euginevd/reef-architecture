---
id: STD-024
name: Software supply chain
owner: Chief information security officer
type: standard
strength: must
---

Packages and images come from one registry, and only signed images run.

Why: a poisoned package can’t slip in.  
Passes: the build pulls from Artifactory and signs its image.  
Fails: the server runs an image straight from a public site.

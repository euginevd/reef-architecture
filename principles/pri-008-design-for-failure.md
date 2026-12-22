---
id: PRI-008
name: Design for failure
owner: Architecture review board
type: principle
strength: must
---

Every critical service has a tested fallback.

It passes when it has a recovery tier and, by the second review, a dated test that meets it.

Why: regions, suppliers and models all fail.  
For a project: pick a recovery tier and test it ([Technology 3](../docs/technology.md#3-recovery-tiers)).  
Passes: Important tier, with a test that came back in three hours.  
Fails: a tier with no test date.

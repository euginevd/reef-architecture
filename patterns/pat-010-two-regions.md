---
id: PAT-010
name: Failing over between two regions
owner: Architecture review board
type: pattern
strength: should
---

Sydney and Melbourne both hold what a critical or important service needs, so losing one isn’t the end.

1. The recovery tier decides the shape ([Technology 3](../docs/technology.md#3-recovery-tiers)): Critical runs in both regions, and Important has a warm standby in Melbourne.
2. Data is copied as it changes, inside the tier’s limit. Locked backups are extra, because a copy repeats a mistake.
3. Everything it relies on is in both regions too: sign-in, keys, secrets, the network and suppliers.
4. A health check spots the loss. The switch is one rehearsed step, and says who can take it.
5. Only one region at a time can change a given record, so nothing splits in two.
6. Going back is rehearsed as well, with the data compared first.

It never fails over outside Australia.

Meets: [PRI-008](../principles/pri-008-failure.md), [STD-001](../standards/std-001-residency.md) and [STD-041](../standards/std-041-immutable-backups.md).

Why: a plan that needs Sydney to be up isn’t a plan for losing Sydney.  
Passes: a dated test cuts Sydney off, and the service is back in 12 minutes with two minutes of data lost.  
Fails: Melbourne has the app, but its keys are only in Sydney.

---
id: PRI-003
name: Reuse, then buy, then build
owner: Architecture review board
type: principle
strength: must
---

Use what the group already has. If nothing fits, buy. Build only what sets a company apart or keeps control of Restricted data.

It passes when every tool is in [Technology 1](../docs/technology.md#1-tools) or the architecture review board agreed to the new one, and the record compares a bought product before anything is built.

Why: there’s less to run, secure and pay for, and people’s time goes where it counts.  
For a project: check [Technology 1](../docs/technology.md#1-tools), the [patterns](../docs/standards.md#patterns) and the [blueprints](../blueprints/README.md) first, then compare bought products, and record the choice.  
Passes: logs go to the group’s Microsoft Sentinel, and the record says why neither of two products fits.  
Fails: the team brings its own logging tool, or the design starts with “we will build”.

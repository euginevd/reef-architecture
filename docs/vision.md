# Vision

How the group wants its technology built, whichever company or project it’s for.

## 1. Principles

Every design follows these. They answer the goals and risks in [Context 2](context.md#2-drivers). All eight are must rules, owned by the architecture review board. Their IDs run from [PRI-001](../principles/pri-001-secure-by-default.md) to [PRI-008](../principles/pri-008-design-for-failure.md), in this order (*proposed*).

| Principle | What it says |
| --- | --- |
| [PRI-001 Secure by default](../principles/pri-001-secure-by-default.md) | Controls are on from the start |
| [PRI-002 Cloud first](../principles/pri-002-cloud-first.md) | New work goes through the landing zone, unless data or latency rules say otherwise |
| [PRI-003 Buy before build](../principles/pri-003-buy-before-build.md) | Build only what sets a company apart or keeps control of Restricted data |
| [PRI-004 Reuse before new](../principles/pri-004-reuse-before-new.md) | Shared platforms and patterns come first |
| [PRI-005 Business owns its data](../principles/pri-005-business-owns-its-data.md) | Every data set has an owner, a company and a class |
| [PRI-006 Everything as code](../principles/pri-006-everything-as-code.md) | Infrastructure, policy and settings live in Git and deploy through pipelines |
| [PRI-007 People decide](../principles/pri-007-people-decide.md) | AI and automation recommend; a person decides anything material |
| [PRI-008 Design for failure](../principles/pri-008-design-for-failure.md) | Every critical service has a tested fallback |

Each one’s file also has why it’s there and what it means for a project.

A project that departs from one needs an exception, which only the architecture review board can allow. It goes in the project’s own Decisions tab with the reason, an owner and an end date within 12 months. When it ends, the project fixes it or asks again.

### 1.1 Checks

How a design review tells whether a design follows each principle. A yes needs something to show for it, and a promise doesn’t count. The examples are *proposed*.

Each principle’s file says when it passes, with one example that passes and one that fails.

## 2. AI policy

Every agent meets ten rules before the model risk committee approves it. They’re based on Australia’s AI Ethics Principles, and each one is written out in [Standards 6](../README.md#standards-6):

1. **Owned** ([STD-026](../standards/std-026-owned.md))
2. **Registered** ([STD-027](../standards/std-027-registered.md))
3. **People decide** ([STD-028](../standards/std-028-people-decide.md))
4. **Approved models only** ([STD-029](../standards/std-029-approved-models-only.md))
5. **Least data** ([STD-030](../standards/std-030-least-data.md))
6. **Tested before release** ([STD-031](../standards/std-031-tested-before-release.md))
7. **Fair** ([STD-032](../standards/std-032-fair.md))
8. **Traceable** ([STD-033](../standards/std-033-traceable.md))
9. **Own identity** ([STD-034](../standards/std-034-own-identity.md))
10. **Stoppable** ([STD-035](../standards/std-035-stoppable.md))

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

A project that departs from one needs an exception, which only the architecture review board can allow ([Risk 5](../risk/exceptions.md#5-exceptions)).

### 1.1 Checks

How a design review tells whether a design follows each principle. A yes needs something to show for it, and a promise doesn’t count. The examples are *proposed*.

Each principle’s file says when it passes, with one example that passes and one that fails.

## 2. AI policy

What the group commits to with AI is [POL-002](../policies/pol-002-responsible-ai.md). Under it are ten rules that every agent meets before the model risk committee approves it. They’re standards, [STD-026](../standards/std-026-agent-ownership.md) to [STD-035](../standards/std-035-agent-kill-switch.md) ([Standards 6](standards.md#standards-6)).

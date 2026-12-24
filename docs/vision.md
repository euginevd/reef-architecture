# Vision

How the group wants its technology built, whichever company or project it’s for.

## 1. Principles

What the group believes about design. Every design follows all ten. They answer the goals and risks in [Context 2](context.md#2-drivers), and the first four matter most in a bank. All ten are must rules, owned by the architecture review board.

| Principle | What it says |
| --- | --- |
| [PRI-001 Secure by default](../principles/pri-001-secure.md) | Controls are on from the start, and new work goes on the landing zone |
| [PRI-008 Design for failure](../principles/pri-008-failure.md) | Every critical service has a tested fallback |
| [PRI-007 People decide](../principles/pri-007-people-decide.md) | AI and automation recommend; a person decides anything material |
| [PRI-009 Compliant by design](../principles/pri-009-compliant.md) | Regulators’ rules are built in from the start |
| [PRI-003 Reuse, then buy, then build](../principles/pri-003-buy-first.md) | Use what the group has, then buy, and build only what sets a company apart or keeps control of Restricted data |
| [PRI-005 Business owns its data](../principles/pri-005-data-owners.md) | Every data set has an owner, a company and a class |
| [PRI-006 Everything as code](../principles/pri-006-as-code.md) | Infrastructure, policy and settings live in Git and deploy through pipelines |
| [PRI-010 Design for change](../principles/pri-010-change.md) | Any part can be replaced without a rebuild |
| [PRI-011 API first](../principles/pri-011-api-first.md) | Systems share what they do through clear, versioned interfaces |
| [PRI-012 Keep it simple](../principles/pri-012-simple.md) | The simplest design that meets the need wins |

A project that departs from one needs an exception, which only the architecture review board can allow ([Risk 5](../risk/exceptions.md#5-exceptions)).

### 1.1 Checks

Each principle’s file says when a design passes, with why it’s there, what it means for a project, and one example that passes and one that fails. A yes needs something to show for it, and a promise doesn’t count.

## 2. AI policy

What the group commits to with AI is [POL-002](../policies/pol-002-responsible-ai.md). The seven [AI standards](standards.md#ai) put it into practice, and every agent meets them before the model risk committee approves it.

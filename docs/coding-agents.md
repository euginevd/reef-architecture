# Coding agents

How GitHub Copilot and Claude Code go through the [delivery lifecycle](lifecycle.md), like any other system. It’s the worked example of a tool that people started using first. The checks are catching up, and **nobody has approved any of it yet**.

- **What was chosen:** Copilot as the baseline, and Claude Code for agentic work, on two routes ([decision 0086](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0086-coding-agents.md)). The decision picks the design and approves nothing for use.
- **What’s missing:** both are in use with no rating and no model owner. Neither exception is signed ([GEX-12](../risk/exceptions.md#gex-12) and [GEX-23](../risk/exceptions.md#gex-23)).
- **Who answers for them:** the chief information officer, as the business owner ([AIS-05](../risk/ai-systems.md#ais-05)). That makes them the sponsor too.

## Routes

| Route | Who uses it | What it needs first |
| --- | --- | --- |
| Claude Enterprise, with sign-in through Entra ID | Most teams, for repos classed Internal | GEX-12 and GEX-23 signed, and the model risk committee’s check, because data leaves Australia |
| Amazon Bedrock in Sydney and Melbourne | Payments, and any repo with Confidential or Restricted data | GEX-12 signed, and the committee’s check |

**A repo with no class counts as Restricted** ([POL-004.2](../policies/pol-004-data-handling.md)). None has a class recorded, so until its owner sets one, a repo can only use Bedrock. The suggested classes are [below](#class-of-each-repo).

**On Bedrock, the model decides where a request goes.** [Claude Opus 5.5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html) has an Australian profile that stays between Sydney and Melbourne. [Opus 5.6](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-6.html) only has a global one from here, so this route can’t use it yet. Checked on 31 December 2026.

## Class of each repo

Each repo’s owner picks its class by 31 March 2027. Start at the top, and stop at the first row that fits.

| The repo | Suggested class | Route |
| --- | --- | --- |
| Holds customer data, even in a test file or its history | Restricted, until the data is out of the files and the history | Bedrock |
| Runs payments, or its code would help someone commit fraud or get past a security control | Confidential | Bedrock |
| Holds strategy, internal financials or staff data | Confidential | Bedrock |
| Anything else | Internal | Claude Enterprise, once GEX-12 and GEX-23 are signed and the model risk committee has checked it |

Most repos should end up Internal, but nobody has counted them. A repo with a password or key in it isn’t ready for either route until the secret is changed and taken out. If the owner isn’t sure, the repo takes the higher class.

## Path

It’s the full one, by the three questions in [Approvals](approvals.md).

| Question | Answer |
| --- | --- |
| Cost over three years | More than A$1 million for Claude Code alone. About 500 people write code, and Anthropic’s average is US$150 to US$250 a developer each month. That’s US$2.7 million to US$4.5 million if they all use it, before any seat fees |
| Confidential or Restricted data | Yes. [GitHub](../systems/github.md) holds the code, and it’s Confidential |
| Would the whole group rely on it | Yes, once every team has it |

The investment committee approves the money. The model risk committee approves each agent before anyone uses it, a pilot included.

## Phases

The [Claude Code handbook](https://arcvault.com.au/ai/claude-code) teaches the same journey in four parts. Plan is phases 1 to 4, Pilot is phase 5, Roll out is phase 6 and Run is phase 7.

| Phase | What it means here | What’s recorded today |
| --- | --- | --- |
| 1. Initiate | Someone says what problem the agents solve | Decision 0086 has the reason: staff already have personal accounts nobody can see, and code can leave Australia |
| 2. Business case | Cost, benefit and risk. What Claude Code adds to Copilot, because the group reuses before it buys ([PRI-003](../principles/pri-003-buy-first.md)). A pilot first, then the rollout | Nothing |
| 3. Mobilise | A project manager, one use case, a pilot team, and a baseline taken before the pilot | Nothing |
| 4. Design | Both routes, the class of each repo, central settings, sign-in, tool access and logging. Then a [threat model](../templates/threat-model.md), and the [AI](../templates/ai-impact.md) and [supplier](../templates/supplier.md) checks | Guardrails for the laptop, the repo and the pipeline are in the [delivery spec](https://github.com/euginevd/landing-zones/blob/main/docs/spec/delivery.md#ai-sdlc-guardrails). None of the forms is filled in |
| 5. Build and test | The settings are tested on a few laptops. Then a 30-day pilot on real work, against the baseline | Nothing |
| 6. Transition | Team by team, with training, support guides and a named champion for each group of teams | Nothing |
| 7. Operate | Use, cost and what the agents can reach are checked every month. Benefits are checked after six months | People already use both, so this phase started first |
| 8. Retire | Access and keys are cut, and the settings and tools come off every laptop | Not started |

A pilot that misses its target can stop there. That’s cheaper than a rollout nobody needed.

## Rules that already apply

There’s no separate standard for coding agents, because these cover them:

- **Merging, tools and logging:** [STD-022.3](../standards/std-022-change-control.md). [GEX-01](../risk/exceptions.md#gex-01) is the exception for three repos.
- **Owners and the inventory:** [STD-026](../standards/std-026-agent-ownership.md).
- **Models:** [STD-029](../standards/std-029-approved-models.md).
- **Suppliers:** [STD-042.1](../standards/std-042-supplier-risk.md).
- **What people can type in:** [POL-005.3](../policies/pol-005-acceptable-use.md). Neither agent is approved, so nothing Confidential or Restricted should go in. No repo has a class, so all the code counts as Restricted, and today’s use already breaks this one.

## Rating

**Proposed: Medium.** By the [group’s levels](../risk/ai-systems.md#how-theyre-rated), staff rely on them and they read Confidential data. They don’t shape a decision about a customer, money or a regulator, so they aren’t High. The model risk committee decides, and it hasn’t met.

This is the rating of the AI system. The risk of using them today is High, and it’s in [GEX-12](../risk/exceptions/gex-12.md#risk).

## Order of work

The dates are already in [the 2027 plan](../compliance/plan.md). This is the order they need.

1. **By 31 January 2027:** the chief information officer finds out what both agents can reach, and takes away what they don’t need.
2. **By 28 February:** GEX-12 is signed or refused, and each agent has a model owner. GEX-23 is Medium, so it has until 31 March. The model risk committee checks the models’ suppliers.
3. **By 31 March:** each repo’s owner [classes it](#class-of-each-repo), and Claude Enterprise is blocked on the ones that aren’t Internal.
4. **Next, with no date yet:** the business case, and phases 3 and 4.
5. **By 30 June:** the committee rates both agents, and both exceptions end.

If GEX-12 is refused, both agents are switched off until they’re approved. If only GEX-23 is refused, Internal code uses Bedrock too.

## Not known yet

- **Laptops:** central settings need a way onto each one, and nobody manages staff laptops yet ([GEX-08](../risk/exceptions.md#gex-08)). Everyone is covered by 30 November 2027, after GEX-12 ends. Claude Enterprise can send settings once someone signs in, and that doesn’t reach the Bedrock teams.
- **The route today:** how people reach Claude Code now, and how many use personal accounts. The landing zone isn’t live, so it isn’t through there.
- **Numbers:** how many people use each agent, what they cost now, and what they save.
- **The pilot:** the use case, the team and the target.

## Where it comes from

- **Cost:** Anthropic’s [cost guide for Claude Code](https://code.claude.com/docs/en/costs), read on 31 December 2026. The sum is 500 people, for 36 months. Copilot’s cost isn’t in it, and neither are Claude Enterprise’s seat fees.
- **Number of people:** [GEX-12](../risk/exceptions/gex-12.md#risk).

# Coding agents

How GitHub Copilot and Claude Code go through the [delivery lifecycle](lifecycle.md), like any other system. It’s the worked example of a tool that people started using first. The checks are catching up, and **nobody has approved any of it yet**.

- **What was chosen:** Copilot as the baseline, and Claude Code through Amazon Bedrock in Sydney for agentic work, with central settings and logging for both ([decision 0052](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0052-coding-agents.md)).
- **What’s missing:** both are in use with no rating, no model owner and no signed exception ([GEX-12](../risk/exceptions.md#gex-12)).
- **Who answers for them:** the chief information officer, as the business owner ([AIS-05](../risk/ai-systems.md#ais-05)). That makes them the sponsor too.

## Path

It’s the full one, by the three questions in [Approvals](approvals.md).

| Question | Answer |
| --- | --- |
| Cost over three years | More than A$1 million for Claude Code alone. About 500 people write code, and Anthropic’s average is US$150 to US$250 a developer each month. That’s US$2.7 million to US$4.5 million if they all use it |
| Confidential or Restricted data | Yes. [GitHub](../systems/github.md) holds the code, and it’s Confidential |
| Would the whole group rely on it | Yes, once every team has it |

The investment committee approves the money. The model risk committee approves each agent before anyone uses it, a pilot included.

## Phases

| Phase | What it means here | What’s recorded today |
| --- | --- | --- |
| 1. Initiate | Someone says what problem the agents solve | Decision 0052 has the reason: engineers use them anyway, and unapproved ones can send code offshore |
| 2. Business case | Cost, benefit and risk. What Claude Code adds to Copilot, because the group reuses before it buys ([PRI-003](../principles/pri-003-buy-first.md)). A pilot first, then the rollout | Nothing |
| 3. Mobilise | A project manager, one use case, a pilot team, and a baseline taken before the pilot | Nothing |
| 4. Design | The route to the model, central settings, sign-in, tool access and logging. Then a [threat model](../templates/threat-model.md), and the [AI](../templates/ai-impact.md) and [supplier](../templates/supplier.md) checks | Guardrails for the laptop, the repo and the pipeline are in the [delivery spec](https://github.com/euginevd/landing-zones/blob/main/docs/spec/delivery.md#ai-sdlc-guardrails). None of the forms is filled in |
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
- **What people can type in:** [POL-005.3](../policies/pol-005-acceptable-use.md). Neither agent is approved, so nothing Confidential or Restricted should go in. The group’s code is Confidential, so today’s use already breaks this one.

## Rating

**Proposed: Medium.** By the [group’s levels](../risk/ai-systems.md#how-theyre-rated), staff rely on them and they read Confidential data. They don’t shape a decision about a customer, money or a regulator, so they aren’t High. The model risk committee decides, and it hasn’t met.

This is the rating of the AI system. The risk of using them today is High, and it’s in [GEX-12](../risk/exceptions/gex-12.md#risk).

## Order of work

The dates are already in [the 2027 plan](../compliance/plan.md). This is the order they need.

1. **By 31 January 2027:** the chief information officer finds out what both agents can reach, and takes away what they don’t need.
2. **By 28 February:** GEX-12 is signed or refused, and each agent has a model owner. The model risk committee checks the models’ suppliers.
3. **Next, with no date yet:** the business case, then phases 3 and 4.
4. **By 30 June:** the committee rates both agents, and GEX-12 ends.

If GEX-12 is refused, both agents are switched off until they’re approved.

## Not known yet

- **Laptops:** central settings need a way onto each one, and nobody manages staff laptops yet ([GEX-08](../risk/exceptions.md#gex-08)). Everyone is covered by 30 November 2027, after GEX-12 ends. Another way to send the settings hasn’t been looked at.
- **The route today:** whether everyone who uses Claude Code goes through Bedrock in Sydney. The landing zone isn’t live, so it isn’t through there.
- **Numbers:** how many people use each agent, what they cost now, and what they save.
- **The pilot:** the use case, the team and the target.

## Where it comes from

- **Cost:** Anthropic’s [cost guide for Claude Code](https://code.claude.com/docs/en/costs), read on 31 December 2026. The sum is 500 people, for 36 months. Copilot’s cost isn’t in it.
- **Number of people:** [GEX-12](../risk/exceptions/gex-12.md#risk).

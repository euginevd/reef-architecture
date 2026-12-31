# GEX-23

- **Number:** GEX-23
- **Owner:** Chief information officer
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 30 June 2027, if it’s signed
- **Project:** Claude Code on Claude Enterprise, for Internal code
- **Company:** Group

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[Data 1](../../docs/data.md#1-classes), under [POL-004.1](../../policies/pol-004-data-handling.md): Internal data may live in “any approved region”, which means Sydney, Melbourne or Singapore.

**What it covers:** prompts, answers and code from repos whose owner has classed them Internal. A repo with no class counts as Restricted ([POL-004.2](../../policies/pol-004-data-handling.md)), so it isn’t covered. Neither is anything Confidential or Restricted, or any payments code. Those use Amazon Bedrock in Sydney and Melbourne ([decision 0086](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0086-coding-agents.md)).

## Why

Decision 0086 picked Claude Enterprise for most teams, so accounts, settings and usage are managed in one place. Anthropic [stores its data in the United States](https://privacy.claude.com/en/articles/7996890-where-are-your-servers-located-do-you-host-your-models-on-eu-servers), and may process it there or in Europe, Asia or Australia. The only place it offers to limit processing to is the United States. Bedrock for everyone was the other choice, and it has no admin console.

## Risk

Internal code and designs are kept in another country, under its laws. Someone who got hold of them could learn how the shared platform is protected. A repo with the wrong class could send Confidential code too. **Medium:** Internal code holds no customer data, and an attacker would still need a way in.

## In the meantime

- Nothing goes to Claude Enterprise under this until it’s signed.
- Anthropic’s [commercial terms](https://code.claude.com/docs/en/data-usage) say it doesn’t train on the group’s code unless the group opts in. It keeps prompts and answers for 30 days as standard, and for [up to two years](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data) if they’re flagged for misuse. Reef has no recorded contract with it.
- The [delivery spec](https://github.com/euginevd/landing-zones/blob/main/docs/spec/delivery.md#ai-sdlc-guardrails) stops coding agents reading .env and .tfvars files, where secrets sit. Designed, and not tested.
- Nothing yet stops someone opening a Confidential repo with a Claude Enterprise account.

## End date

30 June 2027, the same day as [GEX-12](../exceptions.md#gex-12). Before anyone starts, the chief information officer has each repo classed by its owner, and blocks Claude Enterprise on the ones that aren’t Internal. By the end date, either Anthropic offers processing and storage in an approved region, or Internal code moves to Bedrock, or they ask again.

## Who agreed

Nobody yet. The group risk committee approves it, because the owner is the CISO’s manager. Two other yeses come first, and this doesn’t replace them: GEX-12, and the model risk committee’s check of any use that sends data out of Australia ([STD-042.1](../../standards/std-042-supplier-risk.md)).

## What’s left

Medium. The class of each repo decides what leaves, and people can get that wrong. Low once the block is tested.

## Comes back early if

Confidential code turns up in Claude Enterprise, a repo changes class, or Anthropic changes where it keeps data or for how long.

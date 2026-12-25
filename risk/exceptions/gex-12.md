# GEX-12

- **Number:** GEX-12
- **Owner:** Chief information officer
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 30 June 2027, if it’s signed
- **Project:** GitHub Copilot, Claude Code and the allowed models
- **Company:** Group

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[STD-026.1](../../standards/std-026-agent-ownership.md): every agent has a named business owner and model owner. [STD-026.2](../../standards/std-026-agent-ownership.md): every agent is risk-rated and in the inventory. [STD-042.1](../../standards/std-042-supplier-risk.md): the model risk committee checks each new supplier of AI models before anyone uses it. [STD-029.1](../../standards/std-029-approved-models.md): agents use “only the models on the approved list”.

## Why

Nobody rated the two agents when they were brought in. The models on the [allowed list](../../docs/technology.md#2-ai-models) were checked for where they run, and the committee hasn’t checked their suppliers. No committee has met, and nobody has named a model owner for any AI system.

## Risk

Code with a hole or a secret in it gets through, or private code goes where it shouldn’t. **High:** about 500 people write code, and some of it runs live systems.

## In the meantime

- Copilot’s data can leave Australia unless it’s limited to models that keep it here ([GitHub](../../systems/github.md)), so no Restricted data should go near it. Not checked.
- In the repos linked from here, every change passes the same checks, whoever wrote it.
- Those repos run nothing live. Teams that look after live systems use the same tools, and nobody has checked what the tools can reach there.

## End date

30 June 2027. Each business owner names a model owner by 28 February. The chief information officer finds out what the two agents can reach by 31 January, and takes away what they don’t need. The model risk committee checks the models’ suppliers at its first meeting, by 28 February, then rates both agents ([AIS-05](../ai-systems.md#ais-05)).

## Who agreed

Nobody yet. The chief risk officer approves it, and the group board agrees to the plan and what’s left, because the group’s limit on AI models is broken.

## What’s left

High until both agents are rated and what they can reach is checked. Medium after that, and lower if a person reviews every change ([GEX-01](../exceptions.md#gex-01)).

## Comes back early if

An agent gets a new tool, or can reach a live system.

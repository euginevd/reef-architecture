# AI

One safe way to use AI models and run agents. **Owner:** head of cloud, with the chief risk officer for the rules. **Run by:** the platform team.

*landing-zones is code only, so nothing here is connected to a live cloud yet.*

| Part | What it does |
| --- | --- |
| Approved models | Only the ones in [Technology 2](../docs/technology.md#2-ai-models) work. The rest are blocked |
| Agent identity | Each agent has its own, so its actions can be traced and it can be switched off alone |
| Tool gateway | Holds the list of tools an agent may use and the limits on each, outside the model |
| Safety filters | Check what goes into a model and what comes out, on every call |
| Kill switch | Stops one team’s agents in minutes |
| Spend limits | A monthly budget for each account, with alerts |

- **One list of agents:** every agent is in ServiceNow with its owner, model, tools and risk rating ([STD-026.2](../standards/std-026-agent-ownership.md)). [Risk 8](../risk/ai-systems.md#8-ai-systems) is the short version. An agent that isn’t on it gets an owner, or it’s switched off.
- **A project gets:** all of the above from its first day, and a [blueprint](../blueprints/ai-agent.md) to start from.
- **How agents work:** [PAT-008](../patterns/pat-008-agent-tools.md) when they use tools, and [PAT-009](../patterns/pat-009-document-answers.md) when they answer from documents.
- **Rules:** the seven [AI standards](../docs/standards.md#ai).
- **Detail:** [standards/ai-agents](https://github.com/euginevd/landing-zones/blob/main/docs/standards/ai-agents.md) in landing-zones.
- **Not there yet:** AWS’s own model gateway and agent identity service. The platform uses stand-ins until LZ-30 ([Roadmap 4](../docs/roadmap.md#4-technical-debt)).

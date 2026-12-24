# Blueprints

A blueprint is a whole design to copy, made of patterns, so a team starts from something already worked out. Another name for one is a reference architecture.

| Blueprint | Use it for |
| --- | --- |
| [Base](base.md) | Every app |
| [Web app](web-app.md) | An app people open in a browser or on a phone |
| [Data platform](data-platform.md) | Reports and analysis |
| [AI agent](ai-agent.md) | An agent that gathers and drafts, with a person approving |
| [API service](api-service.md) | A service other systems call |
| [AI assistant](ai-assistant.md) | Answers from the group’s own documents |
| [Critical service](critical-service.md) | A service that has to survive losing a region |
| [Bought service](bought-service.md) | Software a supplier runs for the group |
| [Data-centre system](data-centre-system.md) | A system in the group’s own data centres, until it moves |

- **How to use one:** pick the closest, start from its patterns and standards, and write down what you change.
- **If none fits:** take the design to the review board. If a second team needs it too, it becomes a new blueprint.
- **Code:** where landing-zones has built one, its page links to the code ([what’s tested](../docs/assurance.md#2-evidence-levels)).
- **Patterns with no blueprint:** [PAT-001](../patterns/pat-001-interface.md), [PAT-004](../patterns/pat-004-zero-trust.md) and [PAT-006](../patterns/pat-006-step-wise.md) apply across the whole group.

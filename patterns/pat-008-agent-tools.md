---
id: PAT-008
name: AI agents using tools, with a person approving
owner: Chief risk officer
type: pattern
strength: must
---

An agent gathers and drafts. A person approves anything that materially affects a customer, money or a report to a regulator. Code can make small payments, inside a limit the business owner signed ([STD-028](../standards/std-028-human-oversight.md)).

1. Each agent has its own identity, and reaches tools only through the tool gateway.
2. The gateway holds the list of tools and the limits, outside the model. Tools read by default.
3. What a tool or a document says back is data, and never an instruction.
4. Before a tool changes something that matters, the work stops. A named person sees what the agent wants to do, why and on what evidence, then says yes or no.
5. Code does what was approved, once, and nothing else.
6. One trace ID covers the request, the tools, the approval and the result.
7. The kill switch stops it in minutes, and staff carry on by hand.

Meets: [PRI-007](../principles/pri-007-people-decide.md), [STD-026](../standards/std-026-agent-ownership.md), [STD-028](../standards/std-028-human-oversight.md), [STD-029](../standards/std-029-approved-models.md), [STD-033](../standards/std-033-agent-traceability.md), [STD-035](../standards/std-035-kill-switch.md) and [STD-036](../standards/std-036-prompt-injection.md).

Why: a model can be wrong or tricked, so the limits and the last word sit outside it.  
Passes: the agent drafts a suspicious matter report, and an analyst reads, changes and lodges it.  
Fails: the agent has a tool that closes an account, and the prompt asks it to be careful.

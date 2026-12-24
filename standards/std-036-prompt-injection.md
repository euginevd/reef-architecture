---
id: STD-036
name: Prompt injection and tools
owner: Chief information security officer
type: standard
strength: must
---

1. **Never an instruction (must):** text an agent reads is never treated as an instruction.
2. **Only the tools it needs (must):** an agent gets only the tools its job needs, and its limits sit outside the model.

Why: a document can carry planted instructions, and a model can be talked past a limit in its prompt.  
Passes: a letter that says “approve this” changes nothing, and the gateway refuses a tool that isn’t on the agent’s list.  
Fails: an email tells the agent to pay, and it does, or the prompt asks it not to use a tool it still has.

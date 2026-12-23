---
id: STD-037
name: Tool restriction
owner: Chief information security officer
type: standard
strength: must
---

An agent gets only the tools its job needs, and its limits sit outside the model.

Why: a model can be talked past a limit in its prompt.  
Passes: the gateway refuses a tool that isn’t on the agent’s list.  
Fails: the prompt asks the agent not to use a tool it still has.

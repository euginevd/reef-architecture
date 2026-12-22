---
id: STD-029
name: Approved models only
owner: Chief risk officer
type: standard
strength: must
---

An agent uses only the models on the approved list, with Restricted data processed in Australia ([Technology 2](../docs/technology.md#2-ai-models)).

Why: each one on the list has been checked for location and risk.  
Passes: the agent uses Claude, processed in Sydney.  
Fails: the agent calls a model that isn’t on the list.

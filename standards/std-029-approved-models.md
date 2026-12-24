---
id: STD-029
name: Approved models, no training
owner: Chief risk officer
type: standard
strength: must
---

1. **Approved models only (must):** an agent uses only the models on the approved list, with Restricted data processed in Australia ([Technology 2](../docs/technology.md#2-ai-models)).
2. **No training on our content (must):** AI providers don’t train on the group’s content. The platform sets the opt-out for everyone.

Why: a model is checked for location and risk before it goes on the list, and customer data can’t turn up in someone else’s answer.  
Passes: the agent uses Claude, processed in Sydney, and the contract and the setting both say no to training.  
Fails: the agent calls a model that isn’t on the list, or staff use a free tool that learns from what they type.

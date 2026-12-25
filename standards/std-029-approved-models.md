---
id: STD-029
name: Approved models, no training
owner: Chief risk officer
type: standard
strength: must
---

1. **Approved models only (must):** an agent uses only the models on the approved list, with Restricted data processed in Australia ([Technology 2](../docs/technology.md#2-ai-models)). The list names model families, such as Claude Sonnet, and not exact versions.
2. **No training on our content (must):** AI providers don’t train on the group’s content. The platform sets the opt-out for everyone.
3. **New versions (must):** a project team moves to a new version of an approved family itself, once it passes the project’s own tests and is processed in Australia, and logs the change. The model risk committee steps in only for a new supplier, or if data would leave Australia.

Why: suppliers and locations are checked before a model is used, teams can keep up with new versions, and customer data can’t turn up in someone else’s answer.  
Passes: the agent uses Claude, processed in Sydney, the contract and the setting both say no to training, and the last change of version is logged with its test results.  
Fails: the agent calls a model that isn’t on the list, a new version goes live untested, or staff use a free tool that learns from what they type.

---
id: STD-033
name: Agent identity and tracing
owner: Chief risk officer
type: standard
strength: must
---

1. **Its own identity (must):** every agent has its own identity, with the least access it needs.
2. **Traceable (must):** every output traces to its inputs and versions, with one trace ID from request to result.

Why: one agent can be traced, or stopped, without the rest, and an auditor can see why it said what it said.  
Passes: each agent’s calls show up under its own name, and one ID shows the prompt, the model and the answer.  
Fails: three agents share one key, or nobody can say which version wrote an answer.

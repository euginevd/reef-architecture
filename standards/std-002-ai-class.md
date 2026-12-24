---
id: STD-002
name: AI data
owner: Chief information security officer
type: standard
strength: must
---

1. **Keeps its class (must):** prompts, answers, agent memory, embeddings and evaluation sets take the highest class of whatever went into them.
2. **Only what’s needed (must):** each step sees only what it needs, and Restricted data never trains a model.

Why: a copy inside an AI tool is still customer data, and a model can’t leak what it never sees.  
Passes: embeddings of claims are Restricted, and the summary step gets the claim, not the whole customer file.  
Fails: embeddings of claims sit in a store marked Internal, or every step gets the full customer record.

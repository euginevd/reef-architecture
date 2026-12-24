---
id: PAT-009
name: AI answering from the group’s own documents
owner: Chief risk officer
type: pattern
strength: must
---

The model answers only from documents the group has approved, and shows which ones.

1. Each document has an owner, a class and a review date before it goes in.
2. The search returns only what the person asking is allowed to open. It’s checked when they ask, and not only when the document is loaded.
3. The answer links to its sources. With no good source, it says it doesn’t know.
4. Text in a document is never an instruction.
5. A changed or deleted document is updated in the search too, with its embeddings.
6. A person is one step away, and the assistant decides nothing about a customer.

Meets: [STD-002](../standards/std-002-ai-class.md), [STD-007.1](../standards/std-007-data-retention.md), [STD-028](../standards/std-028-human-oversight.md), [STD-029](../standards/std-029-approved-models.md), [STD-031](../standards/std-031-agent-evaluation.md) and [STD-036.1](../standards/std-036-prompt-injection.md).

Why: an answer with a source can be checked, and nobody learns something they couldn’t have opened.  
Passes: “You have 28 days”, with a link to the clause.  
Fails: it answers from general knowledge, or quotes a document the person can’t open.

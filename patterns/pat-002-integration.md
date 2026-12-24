---
id: PAT-002
name: Integration inside one company
owner: Architecture review board
type: pattern
strength: should
---

How systems inside one company share data. Sharing between companies is [PAT-001](pat-001-interface.md).

1. **One owner:** each kind of data has one system that holds the master copy ([Data 7](../docs/data.md#7-data-by-system)). Only that system changes it.
2. **An API** when the answer is needed now, such as a balance. It goes through the gateway ([PAT-005](pat-005-api-gateway.md)). Until the gateway is in, two systems in the data centres can talk directly, if the call is signed in, encrypted and logged.
3. **An event** when something has happened, such as a payment. The owner puts it on the company’s shared stream, and any approved system can pick it up.
4. **A batch file** overnight, for reporting only. It has a count and a total, so a missing row shows up.
5. An event carries a reference and only the data its readers need, with its class. A reader copes with the same event twice ([PAT-011](pat-011-safe-failure.md)).

**Which one:** is someone waiting for the answer? Use an API. Does anyone else need to know it happened? Use an event. Is it only for a report? Use a batch file.

Meets: [PRI-011](../principles/pri-011-api-first.md), [STD-051](../standards/std-051-apis.md) and [STD-002.2](../standards/std-002-ai-class.md).

Why: one way for each need, so systems don’t end up wired to each other’s databases.  
Passes: payments puts an event on the stream, and financial crime systems picks it up.  
Fails: the data warehouse reads core banking’s database during the day.

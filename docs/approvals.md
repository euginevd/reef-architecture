# Approvals

Which path a new idea takes, and who can say yes to it. It covers something to buy, like a new tool, and something to build, like an AI agent. Banks call this a delegation of authority: the board sets limits, and people decide within them.

![Cost picks the path, and data or reliance can only move it up](images/approvals.svg)

Three questions pick the path:

| Question | Answer |
| --- | --- |
| 1. What does it cost over three years, running it included? | Up to A$100,000 is the short path. Up to A$1 million is the middle one. More than that is the full one |
| 2. Does it touch Confidential or Restricted data, such as customer details? | Yes moves it up one path |
| 3. Would the whole group rely on it, or a critical operation ([Risk 6](../risk/critical-operations.md#6-critical-operations))? | Yes makes it the full path, whatever it costs |

| Path | Who approves the money | How it’s picked | What gets checked | Forms |
| --- | --- | --- | --- | --- |
| Short | The team’s manager, from their own budget | One quote is enough | A light supplier check by the CISO’s team: who the supplier is, what it would hold and where. The answer goes on the request with its date, and it counts as the assessment [STD-042.1](../standards/std-042-supplier-risk.md) asks for. A trial uses made-up data and has an end date | None. One paragraph on what it is, why, the cost and when it ends |
| Middle | The sponsor backs it, and the company’s chief executive approves it. For a group function, it’s the chief information officer | Two or three quotes | The architecture review board checks the design, and the supplier is assessed | [Business requirements document](../templates/requirements.md), [solution design](../templates/solution-design.md) and [supplier risk assessment](../templates/supplier.md) |
| Full | The sponsor backs it, and the investment committee approves it | A tender, scored | Every step in the [third-party lifecycle](suppliers.md) and every approval in [Context 3](context.md#3-organisation) | The same three, with the scoring filled in, and a [business impact analysis](../templates/business-impact.md) if a critical operation relies on it |

The sponsor is the business owner who wants it and answers for the result. An idea to build something skips the quotes and the supplier forms, unless it needs a supplier.

**On any path:**

- **Money isn’t the only yes.** Someone still accepts the risk that’s left, at the level in [Risk 3](../risk/strategy.md#3-levels). The change advisory board still says yes before it goes live.
- **AI:** the model risk committee approves it before anyone uses it, even in a trial ([POL-002](../policies/pol-002-responsible-ai.md), clauses 2 and 3).
- **What could go wrong:** anything built, or connected to the group’s systems, gets a [threat model](../templates/threat-model.md) before the build.
- **Personal information:** a new use needs a privacy impact assessment ([the form](../templates/privacy-impact.md)).
- **No splitting:** one buy can’t be cut into smaller ones to stay under a limit.
- **Not your own:** nobody approves their own request ([POL-003](../policies/pol-003-access-control.md), clause 4).
- **A trial isn’t a purchase.** If it works, it starts again at question 1.
- **Before go-live:** the project fills in the [go-live checklist](../templates/go-live.md).
- **Keep the answer:** the short path is a ServiceNow request. The other two end in a decision record, in the project’s own repo.

**Three examples.** Illumio and Wiz are already the group’s tools ([Technology 1](technology.md#1-tools)), so these show how each one would go, not what happened.

| Idea | The three answers | Path |
| --- | --- | --- |
| Try Illumio on a few test servers | Small cost, made-up data, and nobody relies on it | Short |
| Buy Wiz for every cloud account | The whole group would rely on it | Full |
| Build an AI agent that reads customer records | It touches Restricted data | Middle at least, and full once it costs more than A$100,000 |

**The limits are made up,** and approximate, for a group this size. The group board sets them, and the head of finance looks after the page.

## Where it comes from

Read on 24 December 2026.

- **What’s material:** [CPS 230](https://www.apra.gov.au/sites/default/files/2026-04/Prudential%20Standard%20-%20CPS%20230%20Operational%20Risk%20Management%20-%20clean.pdf) counts a supplier that a critical operation relies on. It also names core technology services, unless the company can justify leaving one out. It doesn’t name Wiz or tools like it, and Wiz isn’t in [Risk 7](../risk/service-providers.md#7-service-providers), so the business impact analysis is where the group would settle that.
- **The first limit:** the Reserve Bank of Australia’s [own staff rules](https://www.rba.gov.au/information/foi/disclosure-log/pdf/242530.pdf) treat a buy of up to A$100,000 as self-service. Above that, everyone who picks the supplier has to declare their interests.

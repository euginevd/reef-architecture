# AI systems

## 8. AI systems

Every AI system the group builds or uses. The agent inventory in ServiceNow has the detail for each agent ([STD-026.2](../standards/std-026-agent-ownership.md)).

| ID | System | Company | Business owner | What it does | What a person decides | Risk rating | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="ais-01"></a>AIS-01 | aml-agents | Reef Bank | Head of financial crime | Gathers evidence and drafts reports for money laundering alerts | Every alert | High, proposed in its own doc | Being built |
| <a id="ais-02"></a>AIS-02 | travel-claims | UnderCover | Head of claims operations | Assesses travel claims | Any claim that’s large, declined or in doubt | High, proposed in its own doc | Being built |
| <a id="ais-03"></a>AIS-03 | health-assist | Health Assist | Head of member services | Answers members and assesses health claims | Every hospital claim, and any that’s large, declined or in doubt |  | Blueprint |
| <a id="ais-04"></a>AIS-04 | arch-desk | Group | Enterprise architect | Reviews designs against the group’s rules | Every design, signed by a named reviewer | Medium, proposed in its own doc | Being built |
| <a id="ais-05"></a>AIS-05 | GitHub Copilot and Claude Code | Group | Chief information officer | Write code | Every change, before it merges, except in the repos [GEX-01](exceptions.md#gex-01) covers. Not rated or approved yet ([GEX-12](exceptions.md#gex-12)) | Medium, proposed in [Coding agents](../docs/coding-agents.md#rating) | In use |

- **Model owners:** [STD-026.1](../standards/std-026-agent-ownership.md) asks for one each, and none is named ([GEX-12](exceptions.md#gex-12)). Each business owner names theirs by 28 February 2027.
- **Models:** the allowed list is in [Technology 2](../docs/technology.md#2-ai-models).
- **Approval:** the model risk committee hasn’t approved any of these, because no committee has met.
- **Hidden AI:** a bought product with AI switched on inside it belongs here too. None is recorded yet. Every supplier is asked by 30 June 2027 ([Live systems](../compliance/baseline.md)).
- **Models that aren’t AI:** the sums behind a loan decision and the rules that raise a money laundering alert are rated the same way ([POL-002](../policies/pol-002-responsible-ai.md)). Nobody has listed them yet, and the head of model risk does by 30 June 2027.

### How they’re rated

The highest line that fits is the rating.

| Rating | When | What it needs before use |
| --- | --- | --- |
| High | It drafts or shapes a decision about a customer, money or a regulator, or customers talk to it | The full committee, fairness and red team tests, a kill switch test with a date, and a fresh look every six months |
| Medium | Staff rely on it, or it reads Confidential or Restricted data, and it isn’t High | The full committee, evaluation tests, and a fresh look every year |
| Low | It only sees Public or Internal data, and a person checks everything it makes | The committee’s chair, for the whole committee, and a fresh look every year |

**The model risk committee** meets every month. The chief risk officer chairs it. The members are the head of model risk, the CISO, the privacy officer and a business leader from a company that isn’t asking. Three make a quorum, and the chair has to be one. If they can’t agree, the answer is no until the group risk committee decides.

*CISO is the chief information security officer.*

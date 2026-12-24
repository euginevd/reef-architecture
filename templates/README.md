# Templates

Eleven blank forms, in the order a project meets them, so every project answers the same questions.

| Form | When | Who fills it in | Who signs | Asked for by |
| --- | --- | --- | --- | --- |
| [Business requirements document](requirements.md), with supplier scoring | Before going to market, then when the answers come in | Business owner, then everyone who scores | Business owner | [PRI-003](../principles/pri-003-buy-first.md), [POL-006](../policies/pol-006-service-providers.md) |
| [Business impact analysis](business-impact.md) | For each critical operation, every year | The operation’s owner | Company chief executive | [POL-008.1](../policies/pol-008-business-continuity.md) |
| [Continuity plan](continuity-plan.md) | One for each company, every year | Company risk team | The company’s board | [POL-008.3](../policies/pol-008-business-continuity.md) |
| [Supplier risk assessment](supplier.md) | Before signing, and when the service changes | Relationship owner | Chief risk officer | [POL-006.2](../policies/pol-006-service-providers.md), [STD-042](../standards/std-042-supplier-risk.md) |
| [Privacy impact assessment](privacy-impact.md)* | A new use of personal information | Business owner | Privacy officer | [POL-009.3](../policies/pol-009-privacy.md) |
| [AI impact assessment](ai-impact.md) | Any AI system, before the build and after a major change | Model owner | Model risk committee | [POL-002.3](../policies/pol-002-responsible-ai.md) |
| [Solution design](solution-design.md)* | Before the first design review | Solution architect | Architecture review board’s chair | [Assurance 4](../docs/assurance.md#4-design-reviews) |
| [Threat model](threat-model.md) | Before the build, and on any new data flow, tool or agent | Solution security architect | CISO, or whoever they name | [Security 4](../docs/security.md#4-threats), [Approvals](../docs/approvals.md) |
| [Decision record](decision-record.md)* | A choice that’s hard to undo | Whoever makes it | Architecture review board’s chair | [Decisions](../decisions/README.md#the-five-lines) |
| [Risk and exception](exception-request.md)* | A design can’t meet a rule yet, or some risk is left | Business owner, or the risk’s owner | Whoever [Risk 5](../risk/exceptions.md#5-exceptions) or [Risk 3](../risk/strategy.md#3-levels) names | [Risk 5](../risk/exceptions.md#5-exceptions), [Risk 3](../risk/strategy.md#3-levels) |
| [Go-live checklist](go-live.md) | Before anything goes live | Project team | Architecture review board’s chair | [Assurance 4](../docs/assurance.md#4-design-reviews) |

*\* arch-desk has its own version, so the form uses its headings. Nobody needs arch-desk to use one. CISO is the chief information security officer.*

- **One page each:** headings, a question or two under each, and room to answer. If something isn’t known yet, write “Not known yet”.
- **Same top lines:** the [five every record starts with](../decisions/README.md#the-five-lines), then the project and its company.
- **Filled copies stay with the project,** in its own repo. Only the blank form lives here.
- **After an incident:** the questions to answer are in [Incidents](../risk/incidents.md#review).

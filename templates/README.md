# Templates

Twelve blank forms, so every project answers the same questions. The list, the questions and who signs are *proposed*.

## 1. How they work

- **One page each:** headings, a question or two under each, and room to answer. If something isn’t known yet, write “Not known yet”.
- **Same top lines:** the five every record starts with ([Decisions 4](../decisions/README.md#the-five-lines)), then the project and its company.
- **Filled copies stay with the project,** in its own repo. Only the blank form lives here.
- **Fits arch-desk:** it has its own version of the four marked below, so those use its headings. Nobody needs arch-desk to use them.

| Form | When | Who fills it in | Who signs | Asked for by |
| --- | --- | --- | --- | --- |
| 2. [Solution design](solution-design.md) (in arch-desk) | Before the first design review | Solution architect | Architecture review board’s chair | [Assurance 4](../docs/assurance.md#4-design-reviews) |
| 3. [Decision record](decision-record.md) (in arch-desk) | A choice that’s hard to undo | Whoever makes it | Architecture review board’s chair | [Decisions 4](../decisions/README.md#the-five-lines) |
| 4. [Privacy impact assessment](privacy-impact-assessment.md) (in arch-desk) | A new use of personal information | Business owner | Privacy officer | [POL-009.3](../policies/pol-009-privacy.md) |
| 5. [AI impact assessment](ai-impact-assessment.md) | Any AI system, before the build and after a major change | Model owner | Model risk committee | [POL-002.3](../policies/pol-002-responsible-ai.md) |
| 6. [Threat model](threat-model.md) | Before the build, and on any new data flow, tool or agent | Solution security architect | CISO, or whoever they name | [Security 4](../docs/security.md#4-threats) |
| 7. [Supplier risk assessment](supplier-risk-assessment.md) | Before signing, and when the service changes | Relationship owner | Chief risk officer | [POL-006.2](../policies/pol-006-service-providers.md), [STD-042](../standards/std-042-third-party-risk-assessment.md), [STD-043](../standards/std-043-exit-planning.md) |
| 8. [Business impact analysis](business-impact-analysis.md) | For each critical operation, every year | The operation’s owner | Company chief executive | [POL-008.1](../policies/pol-008-business-continuity.md) |
| 9. [Risk acceptance](risk-acceptance.md) | When some risk is left after the design passes | Risk owner | The person at that level | [Risk 3](../risk/strategy.md#3-levels) |
| 10. [Exception request](exception-request.md) (in arch-desk) | A design can’t meet a rule yet | Business owner | Whoever [Risk 5](../risk/exceptions.md#5-exceptions) names | [Risk 5](../risk/exceptions.md#5-exceptions) |
| 11. [Post-incident review](post-incident-review.md) | Within five working days of a serious incident | Incident lead | CISO, or the chief risk officer for an outage | [POL-007.8](../policies/pol-007-incident-response.md), [STD-040](../standards/std-040-incident-response.md) |
| 12. [Business requirements document](business-requirements-document.md) | Before going to market | Business owner | Business owner | [PRI-003](../principles/pri-003-buy-before-build.md), [POL-006](../policies/pol-006-service-providers.md) |
| 13. [Vendor scoring sheet](vendor-scoring-sheet.md) | When the answers to a request for proposal come in | Everyone who scores |  | [PRI-003](../principles/pri-003-buy-before-build.md) |

*CISO is the chief information security officer.*

# Exceptions

## 5. Exceptions

A must rule holds up a design until it’s fixed or has an exception. An exception is a promise to fix something by a date, and never a way around a law.

- **What it covers:** one rule in one place, with its reason and what lowers the risk until it’s fixed.
- **Who agrees:** the asset owner asks, and accepts the residual risk at its level ([Risk 3](strategy.md#3-levels)). For a security rule, platform and security approve it. For one of the eight principles, only the architecture review board can.
- **How long:** 12 months at most. When it ends, the project fixes it or asks again.
- **Where it’s kept:** a project’s exception goes in its own Decisions tab, and one for a cloud guardrail in the [landing-zones register](https://github.com/euginevd/landing-zones/blob/main/policies/exceptions/README.md). A design signed in arch-desk keeps its record there. This register lists the ones the group should know about, with a link.

### 5.1 Register

No exception has been signed. These are the places where a must rule or a principle isn’t met today, so each one needs an exception or a fix.

| ID | Rule | Where | What happens instead | What clears it | Status |
| --- | --- | --- | --- | --- | --- |
| <a id="gex-01"></a>GEX-01 | [STD-025](../standards/std-025-coding-agents-never-merge.md) Coding agents never merge | aml-agents, travel-claims and this repo | A coding agent can merge its own work | AML-08 and TC-08. For this repo, Eugine’s choice of 24 December 2026 ([AGENTS.md](../AGENTS.md#rules-for-agents)) | No exception yet |
| <a id="gex-03"></a>GEX-03 | [STD-004](../standards/std-004-group-held-encryption-keys.md) Group-held encryption keys | landing-zones, on Azure | Keys for Restricted data are imported, so they live inside Azure | LZ-33 | No exception yet |
| <a id="gex-04"></a>GEX-04 | [PRI-003](../principles/pri-003-buy-before-build.md) Buy before build | travel-claims | Its agents are built in-house. Two bought products were compared only afterwards, on 24 December 2026 | [Decision 0103](https://github.com/euginevd/travel-claims/blob/main/docs/decisions/0103-buy-before-build-exception.md) in its repo | Draft, until 23 December 2027 (*proposed*) |
| <a id="gex-05"></a>GEX-05 | [PRI-008](../principles/pri-008-design-for-failure.md) Design for failure | aml-agents, travel-claims and health-assist | They run in Sydney only, so if all of Sydney is lost they may miss their four hours | Amazon Web Services (AWS) offering what they need in Melbourne | No exception yet |

GEX-02 isn’t listed in this public repo, and its number isn’t used again.

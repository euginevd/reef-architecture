# Exceptions

## 5. Exceptions

A must rule holds up a design until it’s fixed or has an exception. An exception is a promise to fix something by a date, and never a way around a law.

- **What it covers:** one rule in one place, with its reason and what lowers the risk until it’s fixed.
- **Who agrees:** the asset owner asks, on [one form](../templates/exception-request.md), and the risk that’s left is accepted at its level ([Risk 3](strategy.md#3-levels)). For a security rule, platform and security approve it. For a principle, only the architecture review board can.
- **How long:** 12 months at most. When it ends, the project fixes it or asks again.
- **Where it’s kept:** a project’s exception goes in its own Decisions tab, and one for a cloud guardrail in the [landing-zones register](https://github.com/euginevd/landing-zones/blob/main/policies/exceptions/README.md). A design signed in arch-desk keeps its record there. This register lists the ones the group should know about, with a link.

### 5.1 Register

No exception has been signed. These are the places where a must rule or a principle isn’t met today. Each has a draft, and a draft allows nothing.

| ID | Rule | Where | What happens instead | What clears it | Status |
| --- | --- | --- | --- | --- | --- |
| <a id="gex-01"></a>GEX-01 | [STD-022.3](../standards/std-022-change-control.md) Coding agents never merge | aml-agents, travel-claims and this repo | A coding agent can merge its own work | AML-08 and TC-08. In this repo it was allowed on purpose on 24 December 2026 ([AGENTS.md](../AGENTS.md#rules-for-agents)) | [Draft](exceptions/gex-01.md), until 23 December 2027 |
| <a id="gex-03"></a>GEX-03 | [STD-003.2](../standards/std-003-encrypted-everywhere.md) Group-held encryption keys | landing-zones, on Azure | Keys for Restricted data are imported, so they live inside Azure | LZ-33 | [Draft](exceptions/gex-03.md), until 23 December 2027 |
| <a id="gex-04"></a>GEX-04 | [PRI-003](../principles/pri-003-buy-first.md) Reuse, then buy, then build | travel-claims | Its agents are built in-house. Two bought products were compared only afterwards, on 24 December 2026 | [Decision 0103](https://github.com/euginevd/travel-claims/blob/main/docs/decisions/0103-buy-before-build-exception.md) in its repo | Draft, until 23 December 2027 |
| <a id="gex-05"></a>GEX-05 | [PRI-008](../principles/pri-008-failure.md) Design for failure | aml-agents, travel-claims and health-assist | They run in Sydney only, so if all of Sydney is lost they may miss their four hours | Amazon Web Services (AWS) offering what they need in Melbourne | [Draft](exceptions/gex-05.md), until 23 December 2027 |
| <a id="gex-06"></a>GEX-06 | [STD-042](../standards/std-042-supplier-risk.md) Supplier checks and exit plans | All eight [service providers](service-providers.md) | None has been assessed, and no exit plan has been tested | An assessment and a rehearsed exit plan for each, starting with AWS | [Draft](exceptions/gex-06.md), until 23 December 2027 |
| <a id="gex-07"></a>GEX-07 | [STD-001](../standards/std-001-residency.md) Customer data stays in Australia | Microsoft 365, ServiceNow and GitHub | Nobody has shown that everything is stored and processed in Australia | A written answer from each supplier, and the settings turned on | [Draft](exceptions/gex-07.md), until 23 December 2027 |

GEX-02 isn’t listed in this public repo, and its number isn’t used again.

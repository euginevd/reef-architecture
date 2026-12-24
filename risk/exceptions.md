# Exceptions

## 5. Exceptions

A must rule holds up a design until it’s fixed or has an exception. An exception is a promise to fix something by a date, and never a way around a law.

- **What it covers:** one rule in one place, with its reason and what lowers the risk until it’s fixed.
- **Who agrees:** the asset owner asks, on [one form](../templates/exception-request.md), and the risk that’s left is accepted at its level ([Risk 3](strategy.md#3-levels)). The rule’s owner approves it, after asking the cloud security architect what it means for the platform. That’s the CISO for a security rule, the chief risk officer for an AI or supplier one, and the architecture review board for the rest and for every principle. Nobody approves their own, so it goes to the group risk committee instead.
- **How long:** 12 months at most. When it ends, the project fixes it or asks again.
- **Where it’s kept:** a project’s exception goes in its own Decisions tab, and one for a cloud guardrail in the [landing-zones register](https://github.com/euginevd/landing-zones/blob/main/policies/exceptions/README.md). A design signed in arch-desk keeps its record there. This register lists the ones the group should know about, with a link.

### 5.1 Register

No exception has been signed. These are the places found so far where a must rule or a principle isn’t met. The live systems haven’t been checked yet ([Live systems](../compliance/baseline.md)), so expect more. Each has a draft, and a draft allows nothing.

| ID | Rule | Where | What happens instead | What clears it | Status |
| --- | --- | --- | --- | --- | --- |
| <a id="gex-01"></a>GEX-01 | [STD-022.1](../standards/std-022-change-control.md) and [STD-022.3](../standards/std-022-change-control.md) A person reviews, and coding agents never merge | aml-agents, travel-claims and this repo | A coding agent can merge its own work | AML-08 and TC-08. In this repo it was allowed on purpose on 24 December 2026 ([AGENTS.md](../AGENTS.md#rules-for-agents)) | [Draft](exceptions/gex-01.md), until 23 December 2027 |
| <a id="gex-03"></a>GEX-03 | [STD-003.2](../standards/std-003-encrypted-everywhere.md) Group-held encryption keys | landing-zones, on Azure | Keys for Restricted data are imported, so they live inside Azure | LZ-33 | [Draft](exceptions/gex-03.md), until 23 December 2027 |
| <a id="gex-04"></a>GEX-04 | [PRI-003](../principles/pri-003-buy-first.md) Reuse, then buy, then build | travel-claims | Its agents are built in-house. Two bought products were compared only afterwards, on 24 December 2026 | [Decision 0103](https://github.com/euginevd/travel-claims/blob/main/docs/decisions/0103-buy-before-build-exception.md) in its repo | Draft, until 23 December 2027 |
| <a id="gex-05"></a>GEX-05 | [PRI-008](../principles/pri-008-failure.md) Design for failure | aml-agents, travel-claims and health-assist | They run in Sydney only, so if all of Sydney is lost they may miss their four hours | Amazon Web Services (AWS) offering what they need in Melbourne | [Draft](exceptions/gex-05.md), until 23 December 2027 |
| <a id="gex-06"></a>GEX-06 | [STD-042](../standards/std-042-supplier-risk.md) Supplier checks and exit plans | Every one of the [service providers](service-providers.md) | None has been assessed, and no exit plan has been tested | An assessment and a rehearsed exit plan for each, starting with AWS | [Draft](exceptions/gex-06.md), until 23 December 2027 |
| <a id="gex-07"></a>GEX-07 | [STD-001](../standards/std-001-residency.md) Customer data stays in Australia | Microsoft 365, ServiceNow and GitHub | Nobody has shown that everything is stored and processed in Australia | A written answer from each supplier, and the settings turned on | [Draft](exceptions/gex-07.md), until 23 December 2027 |
| <a id="gex-08"></a>GEX-08 | [STD-018.2](../standards/std-018-trusted-access.md) Managed devices | Every staff laptop and phone | No tool manages or checks them | The [device design](../designs/devices.md), once there’s money for Microsoft Intune | [Draft](exceptions/gex-08.md), until 23 December 2027 |
| <a id="gex-09"></a>GEX-09 | [STD-006](../standards/std-006-data-loss.md) Data loss prevention | Microsoft 365 | Nothing stops a Restricted file leaving | Microsoft Purview, switched on | [Draft](exceptions/gex-09.md), until 23 December 2027 |
| <a id="gex-10"></a>GEX-10 | [STD-038.2](../standards/std-038-immutable-logging.md) Central monitoring | landing-zones | Alerts from AWS and Microsoft Defender don’t reach Sentinel | The connection, before the first app goes live | [Draft](exceptions/gex-10.md), until the first app goes live, or 23 December 2027 if that’s sooner |
| <a id="gex-11"></a>GEX-11 | [STD-046.1](../standards/std-046-application-register.md) Application register | 19 of the 22 systems | They have no four-letter code | Each owner picks one | [Draft](exceptions/gex-11.md), until 30 June 2027 |
| <a id="gex-12"></a>GEX-12 | [STD-026.2](../standards/std-026-agent-ownership.md), [STD-029.1](../standards/std-029-approved-models.md) and [STD-042.1](../standards/std-042-supplier-risk.md) AI agents rated and approved | GitHub Copilot and Claude Code | They’re in use, and nobody has rated or approved them | The model risk committee’s first meeting | [Draft](exceptions/gex-12.md), until 30 June 2027 |
| <a id="gex-13"></a>GEX-13 | [PRI-001](../principles/pri-001-secure.md) Secure by default | arch-desk | It runs in its own containers, off the landing zone | Moving it, once the landing zone is live | [Draft](exceptions/gex-13.md), until 30 June 2027 |
| <a id="gex-14"></a>GEX-14 | [PRI-003](../principles/pri-003-buy-first.md) Reuse, then buy, then build | aml-agents | The build started before bought products were compared | A build or buy decision before it goes live | [Draft](exceptions/gex-14.md), until 30 June 2027 |

GEX-02 isn’t listed in this public repo, and its number isn’t used again.

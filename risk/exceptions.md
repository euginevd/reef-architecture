# Exceptions

## 5. Exceptions

A must rule holds up a design until it’s fixed or has an exception. An exception is a promise to fix something by a date, and never a way around a law.

- **What it covers:** one rule in one place, with its reason and what lowers the risk until it’s fixed.
- **Who agrees:** the asset owner asks, on [one form](../templates/exception-request.md), and the risk that’s left is accepted at its level ([Risk 3](strategy.md#3-levels)). The rule’s owner approves it, after asking the cloud security architect what it means for the platform. That’s the CISO for a security rule, the chief risk officer for an AI or supplier one, and the architecture review board for the rest and for every principle. Nobody approves their own or their manager’s, so it goes to the group risk committee instead. If a signed exception still leaves a limit in [Risk 2](appetite.md#2-appetite) broken, as for suppliers and AI models, the group board agrees to the plan too. If the review board can’t agree on one the chief information officer owns, the group risk committee decides.
- **How long:** 12 months at most. When it ends, the project fixes it or asks again.
- **Where it’s kept:** a project’s exception goes in its own Decisions tab, and one for a cloud guardrail in the [landing-zones register](https://github.com/euginevd/landing-zones/blob/main/policies/exceptions/README.md). A design signed in arch-desk keeps its record there. This register lists the ones the group should know about, with a link.

### 5.1 Register

No exception has been signed. These are the places found so far where a must rule or a principle isn’t met. The live systems haven’t been checked yet ([Live systems](../compliance/baseline.md)), so expect more. Each has a draft, which says what clears it, and a draft allows nothing.

| ID | Rule | Where | What happens instead | Status |
| --- | --- | --- | --- | --- |
| <a id="gex-01"></a>GEX-01 | [STD-022.1](../standards/std-022-change-control.md) and [STD-022.3](../standards/std-022-change-control.md) A person reviews, and coding agents never merge | aml-agents, travel-claims and this repo | A coding agent can merge its own work | [Draft](exceptions/gex-01.md), until 23 December 2027 |
| <a id="gex-03"></a>GEX-03 | [STD-003.2](../standards/std-003-encrypted-everywhere.md) Group-held encryption keys | landing-zones, on Azure | Keys for Restricted data are imported, so they live inside Azure | [Draft](exceptions/gex-03.md), until 23 December 2027 |
| <a id="gex-04"></a>GEX-04 | [PRI-003](../principles/pri-003-buy-first.md) Reuse, then buy, then build | travel-claims | Its agents are built in-house. Two bought products were compared only afterwards, on 24 December 2026 | [Draft in its repo](https://github.com/euginevd/travel-claims/blob/main/docs/decisions/0103-buy-before-build-exception.md), until 23 December 2027 |
| <a id="gex-05"></a>GEX-05 | [PRI-008](../principles/pri-008-failure.md) Design for failure | aml-agents, travel-claims and health-assist | They run in Sydney only, so if all of Sydney is lost they may miss their four hours | [Draft](exceptions/gex-05.md), until 23 December 2027 |
| <a id="gex-06"></a>GEX-06 | [STD-042](../standards/std-042-supplier-risk.md) Supplier checks and exit plans | Every supplier, starting with the [service providers](service-providers.md) | None has been assessed, and no exit plan has been tested | [Draft](exceptions/gex-06.md), until 23 December 2027 |
| <a id="gex-07"></a>GEX-07 | [STD-001](../standards/std-001-residency.md) Customer data stays in Australia | Cloudflare, Microsoft 365, ServiceNow and GitHub | Nobody has shown that everything is stored and processed in Australia | [Draft](exceptions/gex-07.md), until 23 December 2027 |
| <a id="gex-08"></a>GEX-08 | [STD-018.2](../standards/std-018-trusted-access.md) Managed devices | Every staff laptop and phone | No tool manages or checks them | [Draft](exceptions/gex-08.md), until 23 December 2027 |
| <a id="gex-09"></a>GEX-09 | [STD-006](../standards/std-006-data-loss.md) Data loss prevention | Microsoft 365 | Nothing stops a Restricted file leaving | [Draft](exceptions/gex-09.md), until 23 December 2027 |
| <a id="gex-10"></a>GEX-10 | [STD-038.2](../standards/std-038-immutable-logging.md) Central monitoring | landing-zones | Alerts from AWS and Microsoft Defender don’t reach Sentinel | [Draft](exceptions/gex-10.md), until the first app goes live, or 23 December 2027 if that’s sooner |
| <a id="gex-11"></a>GEX-11 | [STD-046.1](../standards/std-046-application-register.md) Application register | 19 of the 22 systems | They have no four-letter code | [Draft](exceptions/gex-11.md), until 30 June 2027 |
| <a id="gex-12"></a>GEX-12 | [STD-026.2](../standards/std-026-agent-ownership.md), [STD-029.1](../standards/std-029-approved-models.md) and [STD-042.1](../standards/std-042-supplier-risk.md) AI rated and approved | GitHub Copilot, Claude Code and the [allowed models](../docs/technology.md#2-ai-models) | The two agents are in use and the models are switched on in code, and nobody has rated any of them | [Draft](exceptions/gex-12.md), until 30 June 2027 |
| <a id="gex-13"></a>GEX-13 | [PRI-001](../principles/pri-001-secure.md) Secure by default | arch-desk | It runs in its own containers, off the landing zone | [Draft](exceptions/gex-13.md), until 30 September 2027 |
| <a id="gex-14"></a>GEX-14 | [PRI-003](../principles/pri-003-buy-first.md) Reuse, then buy, then build | aml-agents | The build started before bought products were compared | [Draft](exceptions/gex-14.md), until 30 June 2027 |
| <a id="gex-15"></a>GEX-15 | [STD-041](../standards/std-041-immutable-backups.md) Immutable backups | Every bought service, such as Microsoft 365 and Health Assist’s member system | The group has no locked copy of its own | [Draft](exceptions/gex-15.md), until 30 September 2027 |
| <a id="gex-16"></a>GEX-16 | [STD-052](../standards/std-052-switch-off.md) Old systems switched off | BeyondTrust and HashiCorp Vault | CyberArk has replaced them, and they have no switch-off date | [Draft](exceptions/gex-16.md), until 30 June 2027 |
| <a id="gex-17"></a>GEX-17 | [PRI-008](../principles/pri-008-failure.md) Design for failure | Every live system | No recovery test is recorded, and nobody has shown that a standby data centre can be back in 15 minutes | [Draft](exceptions/gex-17.md), until 30 September 2027 |
| <a id="gex-18"></a>GEX-18 | [STD-014.4](../standards/std-014-read-only.md) Admin machines | Everyone who looks after servers, clouds or sign-in | They do admin work on their everyday laptop | [Draft](exceptions/gex-18.md), until 30 September 2027 |
| <a id="gex-19"></a>GEX-19 | [STD-007.1](../standards/std-007-data-retention.md) Keeping data | Travel claims, health claims and member records, complaints, and call recordings | Nobody has set how long they’re kept | [Draft](exceptions/gex-19.md), until 30 June 2027 |
| <a id="gex-20"></a>GEX-20 | [STD-003.2](../standards/std-003-encrypted-everywhere.md) Group-held encryption keys | Microsoft 365, Sentinel, the contact centre, the people system, and Health Assist’s member system, claims system and app | Nobody has shown that the group holds their keys | [Draft](exceptions/gex-20.md), until 23 December 2027 |
| <a id="gex-21"></a>GEX-21 | [STD-049](../standards/std-049-vulnerability-management.md) Vulnerability management | Laptops, firewalls, other network devices and the older cloud accounts | No tool is recorded that finds their security holes | [Draft](exceptions/gex-21.md), until 30 September 2027 |
| <a id="gex-22"></a>GEX-22 | [STD-054.1](../standards/std-054-secure-settings.md) Secure settings | Every server, laptop, network device and bought service | Nobody has approved the settings to start from | [Draft](exceptions/gex-22.md), until 30 April 2027 |

GEX-02 isn’t listed in this public repo, and its number isn’t used again.

# Obligations

## 2. Obligations

What each rule asks for, who owns it and what answers it. The owner makes sure it’s met, and CISO is the chief information security officer. A gap means nothing in the repos covers it yet, and [the 2027 plan](plan.md) says when each one closes. The evidence uses the levels in [Assurance 2](../docs/assurance.md#2-evidence-levels).

| ID | Duty | Owner | Evidence | Gap |
| --- | --- | --- | --- | --- |
| <a id="obl-01"></a>OBL-01 | **CPS 230:** know the critical operations, and set tolerance levels for each | Each company’s chief executive | Designed | No board has set the tolerance levels, and recovery from ransomware would take longer than they allow ([RISK-09](../risk/risks.md#risk-09)) |
| <a id="obl-02"></a>OBL-02 | **CPS 230:** a continuity plan, exercised every year | Each company’s chief executive | Tested with mocks, for recovery settings | No company has a plan yet |
| <a id="obl-03"></a>OBL-03 | **CPS 230:** manage service providers, and send APRA the register each year | Chief risk officer | Tested with mocks, for the exit plan on a request | No provider assessed, no exit plan tested, nobody has recorded that APRA got the first register, and no contract has been compared with CPS 230 |
| <a id="obl-04"></a>OBL-04 | **CPS 234:** clear security roles, and a policy framework | CISO | Designed | Twelve of the thirteen policies are drafts, and no approval date is recorded for the other |
| <a id="obl-05"></a>OBL-05 | **CPS 234:** classify information assets by how critical and sensitive they are | CISO | Tested with mocks, for tags | The classes for Microsoft 365, ServiceNow and GitHub aren’t agreed yet |
| <a id="obl-06"></a>OBL-06 | **CPS 234:** controls that match the threat, at suppliers too | CISO | Tested with mocks | No control is proven in a real cloud |
| <a id="obl-07"></a>OBL-07 | **CPS 234:** detect and respond to incidents, and test the plans every year | CISO | Designed | No test of a plan is recorded, and nobody watches alerts at night |
| <a id="obl-08"></a>OBL-08 | **CPS 234:** test controls, with people who are independent | CISO | Designed | No independent test is recorded |
| <a id="obl-09"></a>OBL-09 | **CPS 220:** a risk strategy, a risk appetite and a yearly review | Chief risk officer | Designed | No board has approved them |
| <a id="obl-10"></a>OBL-10 | **FAR:** name who’s accountable, and send the map and statements | Chief risk officer | Designed | No statements, because the people are made up. The split hasn’t been compared with the regime’s own list |
| <a id="obl-11"></a>OBL-11 | **Privacy Act:** collect, use, protect and delete personal information properly, and say which decisions a computer makes or helps with | Privacy officer | Tested with mocks, for location and separation | No customer privacy policy for any company |
| <a id="obl-13"></a>OBL-13 | **Privacy Act:** assess a suspected data breach, and tell people | Privacy officer | Designed | None in the design |
| <a id="obl-14"></a>OBL-14 | **AML/CTF Act:** a risk assessment, a program, reports on time and no tipping off | Reef Bank’s AML/CTF compliance officer | None here. It’s in aml-agents’ own doc | The bank’s own program and risk assessment aren’t written, and no independent evaluation is recorded |
| <a id="obl-15"></a>OBL-15 | **SOCI Act, and the Cyber Security Act:** report cyber incidents and any ransom payment | CISO | Designed | landing-zones’ runbook doesn’t point here yet |
| <a id="obl-17"></a>OBL-17 | **Scams Prevention Framework, and its industry code made on 21 December 2026:** prevent, detect, disrupt, report and respond to scams | Reef Bank’s chief executive | Designed | The controls aren’t built. How scams get reported isn’t set yet, and nobody has said whether Reef Bank has joined the complaints authority for this |
| <a id="obl-18"></a>OBL-18 | **Consumer Data Right:** share a customer’s data through set interfaces when they ask | Reef Bank’s chief executive | Designed | No product is picked, and nobody has checked what the bank shares today |
| <a id="obl-19"></a>OBL-19 | **Corporations Act:** hold a licence, handle claims fairly and report breaches | Each company’s chief executive | None here. It’s in travel-claims’ own doc | The licence arrangement with the underwriter isn’t written down |
| <a id="obl-20"></a>OBL-20 | **Private Health Insurance Act:** run a health fund by the rules | Health Assist’s chief executive | Designed | Nothing here covers the fund’s other duties. Its own risk team keeps those, and nobody has compared them with what’s done |
| <a id="obl-21"></a>OBL-21 | **PCI DSS:** protect card numbers | CISO | Designed | Nobody has said which kind of assessment the bank needs, or when one was last done |
| <a id="obl-22"></a>OBL-22 | **National Consumer Credit Protection Act:** lend only what suits the customer: ask, check the answers, assess it, and give them the assessment if they ask | Reef Bank’s chief executive | Designed | The checks in today’s lending system haven’t been compared with this |
| <a id="obl-23"></a>OBL-23 | **RG 271, and the Private Health Insurance Act:** answer complaints on time, and tell customers who to go to next | Each company’s chief executive | Designed | No company’s complaints process has been compared with it |
| <a id="obl-24"></a>OBL-24 | **APS 910:** be able to show APRA one view of each depositor, with everything they hold | Reef Bank’s chief executive | Designed | Nobody has checked whether today’s core banking can do it |
| <a id="obl-25"></a>OBL-25 | **CPS 190 and CPS 900:** a plan to recover from severe stress or leave a business in order, and help APRA plan for a failure | Chief risk officer | None here | No plan is recorded. The systems part would come from [Risk 6](../risk/critical-operations.md#6-critical-operations) |
| <a id="obl-26"></a>OBL-26 | **ASX Listing Rule 3.1:** tell the market straight away about anything that would move the share price, a serious breach included | Group chief executive | Designed | The rule in [Incidents](../risk/incidents.md) isn’t agreed, and it has no stand-in or time limit |
| <a id="obl-27"></a>OBL-27 | **Disability Discrimination Act:** don’t shut out customers with disability | Each company’s chief executive | Designed | No app or website has been tested |
| <a id="obl-28"></a>OBL-28 | **Sanctions laws:** don’t deal with anyone on the government’s sanctions list, and report it if someone tries | Reef Bank’s chief executive, and each company’s for its own payments | Designed | Nobody has checked what today’s systems screen |
| <a id="obl-29"></a>OBL-29 | **Corporations Act, whistleblowing:** a policy that lets people speak up safely | Chief risk officer | Designed | The policy is a draft, and no outside service is picked |

<details>
<summary><b>What covers each duty</b></summary>

| Duty | What covers it |
| --- | --- |
| [OBL-01](#obl-01) | [POL-008](../policies/pol-008-business-continuity.md), [Risk 6](../risk/critical-operations.md#6-critical-operations) |
| [OBL-02](#obl-02) | [POL-008](../policies/pol-008-business-continuity.md), [PRI-008](../principles/pri-008-failure.md), [REQ-04](../docs/requirements.md#req-04) |
| [OBL-03](#obl-03) | [POL-006](../policies/pol-006-service-providers.md), [STD-042.1](../standards/std-042-supplier-risk.md), [STD-042.2](../standards/std-042-supplier-risk.md), [REQ-05](../docs/requirements.md#req-05), [Risk 7](../risk/service-providers.md#7-service-providers) |
| [OBL-04](#obl-04) | [POL-001](../policies/pol-001-information-security.md) to [POL-007](../policies/pol-007-incident-response.md), [Roles](../docs/roles.md) |
| [OBL-05](#obl-05) | [POL-004](../policies/pol-004-data-handling.md), [Data 1](../docs/data.md#1-classes), [PRI-005](../principles/pri-005-data-owners.md), [STD-046.1](../standards/std-046-application-register.md) |
| [OBL-06](#obl-06) | The 32 standards, and the 14 guardrails in landing-zones |
| [OBL-07](#obl-07) | [POL-007](../policies/pol-007-incident-response.md), [STD-038.2](../standards/std-038-immutable-logging.md), [STD-040](../standards/std-040-incident-response.md) |
| [OBL-08](#obl-08) | [Compliance 5](testing.md#5-testing) |
| [OBL-09](#obl-09) | [POL-010](../policies/pol-010-risk-management.md), [Risk 1](../risk/strategy.md#1-strategy) and [2](../risk/appetite.md#2-appetite) |
| [OBL-10](#obl-10) | [Compliance 4](accountability.md#4-accountability) |
| [OBL-11](#obl-11) | [POL-009](../policies/pol-009-privacy.md), [POL-002](../policies/pol-002-responsible-ai.md), [STD-028](../standards/std-028-human-oversight.md), [POL-004](../policies/pol-004-data-handling.md), [STD-001](../standards/std-001-residency.md), [STD-007.1](../standards/std-007-data-retention.md), [STD-010.1](../standards/std-010-interfaces.md) to [STD-010.3](../standards/std-010-interfaces.md) |
| [OBL-13](#obl-13) | [POL-007](../policies/pol-007-incident-response.md), [Incidents](../risk/incidents.md), [Compliance 3](deadlines.md#3-deadlines) |
| [OBL-14](#obl-14) | [POL-011](../policies/pol-011-financial-crime.md), aml-agents for alerts, [STD-010.2](../standards/std-010-interfaces.md) for tipping off |
| [OBL-15](#obl-15) | [POL-007](../policies/pol-007-incident-response.md), [Incidents](../risk/incidents.md), [Compliance 3](deadlines.md#3-deadlines) |
| [OBL-17](#obl-17) | [POL-011](../policies/pol-011-financial-crime.md), [Scams](../designs/scams.md) |
| [OBL-18](#obl-18) | [Open banking](../designs/sharing.md) |
| [OBL-19](#obl-19) | [STD-028](../standards/std-028-human-oversight.md) for claims, [Compliance 3](deadlines.md#3-deadlines) |
| [OBL-20](#obl-20) | [Hospitals and Medicare](../designs/hospitals.md), for claims and treatment data |
| [OBL-21](#obl-21) | [Card data](../designs/cards.md), the card marker in [Data 1](../docs/data.md#1-classes), [STD-003.1](../standards/std-003-encrypted-everywhere.md), [STD-009.1](../standards/std-009-company-isolation.md), [STD-019.2](../standards/std-019-private.md) |
| [OBL-22](#obl-22) | [Lending](../designs/lending.md), [STD-028](../standards/std-028-human-oversight.md) |
| [OBL-23](#obl-23) | [POL-012](../policies/pol-012-customer-care.md), [Compliance 3](deadlines.md#3-deadlines) |
| [OBL-24](#obl-24) | [Replacing core banking](../designs/core-banking.md) |
| [OBL-25](#obl-25) | Outside this repo, with finance |
| [OBL-26](#obl-26) | [Incidents](../risk/incidents.md), [Compliance 3](deadlines.md#3-deadlines) |
| [OBL-27](#obl-27) | [STD-053](../standards/std-053-accessible.md), [POL-012](../policies/pol-012-customer-care.md) |
| [OBL-28](#obl-28) | [POL-011](../policies/pol-011-financial-crime.md), [Financial crime systems](../systems/financial-crime.md) |
| [OBL-29](#obl-29) | [POL-013](../policies/pol-013-speaking-up.md) |

</details>

OBL-12 joined [OBL-11](#obl-11) and OBL-16 joined [OBL-15](#obl-15) on 24 December 2026. Those two numbers aren’t used again. [One rule, followed to its proof](../docs/example.md) takes one duty from the law to its test.

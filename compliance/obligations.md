# Obligations

## 2. Obligations

What each rule asks for, and what answers it. A gap means nothing in the repos covers it yet. The proof uses the evidence levels in [Assurance 2](../docs/assurance.md#2-evidence-levels).

| ID | From | What it asks for | What covers it | Proof today | Gap |
| --- | --- | --- | --- | --- | --- |
| <a id="obl-01"></a>OBL-01 | CPS 230 | Know the critical operations, and set tolerance levels for each | [POL-008](../policies/pol-008-business-continuity.md), [Risk 6](../risk/critical-operations.md#6-critical-operations) | Designed | No tolerance level is set |
| <a id="obl-02"></a>OBL-02 | CPS 230 | A continuity plan, exercised every year | [POL-008](../policies/pol-008-business-continuity.md), [PRI-008](../principles/pri-008-design-for-failure.md), [REQ-04](../docs/requirements.md#req-04) | Recovery settings tested with mocks | No company has a plan yet |
| <a id="obl-03"></a>OBL-03 | CPS 230 | Manage service providers, and send APRA the register each year | [POL-006](../policies/pol-006-service-providers.md), [STD-042](../standards/std-042-third-party-risk-assessment.md), [STD-043](../standards/std-043-exit-planning.md), [REQ-05](../docs/requirements.md#req-05), [Risk 7](../risk/service-providers.md#7-service-providers) | Tested with mocks, for the exit plan on a request | No provider assessed, and no exit plan tested |
| <a id="obl-04"></a>OBL-04 | CPS 234 | Clear security roles, and a policy framework | [POL-001](../policies/pol-001-information-security.md) to [POL-007](../policies/pol-007-incident-response.md), [Roles](../docs/roles.md) | Designed | Eight policies are drafts |
| <a id="obl-05"></a>OBL-05 | CPS 234 | Classify information assets by how critical and sensitive they are | [POL-004](../policies/pol-004-data-classification-and-handling.md), [Data 1](../docs/data.md#1-classes), [PRI-005](../principles/pri-005-business-owns-its-data.md), [STD-046](../standards/std-046-application-register.md) | Tested with mocks, for tags | Microsoft 365, ServiceNow and GitHub have no class |
| <a id="obl-06"></a>OBL-06 | CPS 234 | Controls that match the threat, at suppliers too | The 50 standards, and the 14 guardrails in landing-zones | Tested with mocks | None proven in a real cloud |
| <a id="obl-07"></a>OBL-07 | CPS 234 | Detect and respond to incidents, and test the plans every year | [POL-007](../policies/pol-007-incident-response.md), [STD-039](../standards/std-039-central-monitoring.md), [STD-040](../standards/std-040-incident-response.md) | Designed | No test of a plan is recorded |
| <a id="obl-08"></a>OBL-08 | CPS 234 | Test controls, with people who are independent | [Compliance 5](testing.md#5-testing) | Designed | No independent test is recorded |
| <a id="obl-09"></a>OBL-09 | CPS 220 | A risk strategy, a risk appetite and a yearly review | [Risk 1](../risk/strategy.md#1-strategy) and [2](../risk/appetite.md#2-appetite) | Designed | No board has approved them |
| <a id="obl-10"></a>OBL-10 | FAR | Name who’s accountable, and send the map and statements | [Compliance 4](accountability.md#4-accountability) | Designed | No statements, because the people are made up |
| <a id="obl-11"></a>OBL-11 | Privacy Act | Collect, use, protect and delete personal information properly | [POL-009](../policies/pol-009-privacy.md), [POL-004](../policies/pol-004-data-classification-and-handling.md), [STD-001](../standards/std-001-customer-data-stays-in-australia.md), [STD-007](../standards/std-007-data-retention.md), [STD-010](../standards/std-010-approved-interfaces-only.md) to [STD-012](../standards/std-012-restricted-group-access.md) | Tested with mocks, for location and separation | No customer privacy policy for any company |
| <a id="obl-12"></a>OBL-12 | Privacy Act | Say which decisions a computer makes or helps with | [POL-002](../policies/pol-002-responsible-ai.md), [POL-009](../policies/pol-009-privacy.md), [STD-028](../standards/std-028-human-oversight.md) | Designed | The same one |
| <a id="obl-13"></a>OBL-13 | Privacy Act | Assess a suspected data breach, and tell people | [POL-007](../policies/pol-007-incident-response.md), [Compliance 3](deadlines.md#3-deadlines) | Designed | None in the design |
| <a id="obl-14"></a>OBL-14 | AML/CTF Act | A risk assessment, a program, reports on time and no tipping off | aml-agents for alerts, [STD-011](../standards/std-011-prohibited-data-sharing.md) for tipping off | In aml-agents’ own doc | The bank’s own program and risk assessment aren’t written |
| <a id="obl-15"></a>OBL-15 | SOCI Act | Report cyber incidents | [POL-007](../policies/pol-007-incident-response.md), [Compliance 3](deadlines.md#3-deadlines) | Designed | landing-zones’ incident runbook has no steps of its own for it |
| <a id="obl-16"></a>OBL-16 | Cyber Security Act | Report a ransom payment | [POL-007](../policies/pol-007-incident-response.md), [Compliance 3](deadlines.md#3-deadlines) | Designed | The same one |
| <a id="obl-17"></a>OBL-17 | Scams Prevention Framework, and its industry code made on 21 December 2026 | Prevent, detect, disrupt, report and respond to scams | [Scams](../designs/scams.md) | Designed | How scams get reported isn’t set yet, and nobody has said whether Reef Bank has joined the complaints authority for this |
| <a id="obl-18"></a>OBL-18 | Consumer Data Right | Share a customer’s data through set interfaces when they ask | [Open banking](../designs/sharing.md) | Designed | No product is picked |
| <a id="obl-19"></a>OBL-19 | Corporations Act | Hold a licence, handle claims fairly and report breaches | [STD-028](../standards/std-028-human-oversight.md) for claims, [Compliance 3](deadlines.md#3-deadlines) | In travel-claims’ own doc | The licence arrangement with the underwriter isn’t written down |
| <a id="obl-20"></a>OBL-20 | Private Health Insurance Act | Run a health fund by the rules | [Hospitals and Medicare](../designs/hospitals.md), for claims and treatment data | Designed | The rest belongs in health-assist’s doc |
| <a id="obl-21"></a>OBL-21 | PCI DSS | Protect card numbers | [Card data](../designs/cards.md), the card marker in [Data 1](../docs/data.md#1-classes), [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-009](../standards/std-009-company-isolation.md), [STD-020](../standards/std-020-central-ingress-and-egress.md) | Designed | Nobody has said which kind of assessment the bank needs, or when one was last done |

### 2.1 One example

One duty, followed from the law to its proof. It’s the same one [Security 2](../docs/security.md#2-layers) follows from the business side.

| Step | Here | Kept in |
| --- | --- | --- |
| Law | The Privacy Act limits who may see personal information | [Compliance 1](rules.md#1-rules) |
| Obligation | [OBL-11](#obl-11) | [Section 2](#2-obligations) |
| Policy | One company never sees another’s customers without a lawful reason and approval ([POL-009.5](../policies/pol-009-privacy.md)) | [POL-009](../policies/pol-009-privacy.md) |
| Standard | One company gets data from another only through an approved interface ([STD-010](../standards/std-010-approved-interfaces-only.md)) | [Standards 2](../docs/standards.md#standards-2) |
| Requirement | [REQ-01](../docs/requirements.md#req-01), with its control, owner and test | [Requirements](../docs/requirements.md) |
| Control | Separate accounts, networks and keys for each company | [landing-zones](https://github.com/euginevd/landing-zones) |
| Risk | [RISK-01](../risk/risks.md#risk-01), customer data is mixed between companies | [Risk 4](../risk/risks.md#4-risks) |
| Procedure | The incident response runbook, if it happens anyway | [landing-zones](https://github.com/euginevd/landing-zones/blob/main/docs/runbooks/incident-response.md) |
| Proof | One company’s role is refused by another’s storage. Tested with mocks, and not in a real cloud yet | [Assurance 2](../docs/assurance.md#2-evidence-levels) |

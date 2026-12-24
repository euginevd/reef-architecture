# Obligations

## 2. Obligations

What each rule asks for, who owns it and what answers it. The owner makes sure it’s met, and CISO is the chief information security officer. A gap means nothing in the repos covers it yet. The proof uses the evidence levels in [Assurance 2](../docs/assurance.md#2-evidence-levels).

| ID | From | What it asks for | Owner | What covers it | Proof today | Gap |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="obl-01"></a>OBL-01 | CPS 230 | Know the critical operations, and set tolerance levels for each | Each company’s chief executive | [POL-008](../policies/pol-008-business-continuity.md), [Risk 6](../risk/critical-operations.md#6-critical-operations) | Designed | No board has set the tolerance levels |
| <a id="obl-02"></a>OBL-02 | CPS 230 | A continuity plan, exercised every year | Each company’s chief executive | [POL-008](../policies/pol-008-business-continuity.md), [PRI-008](../principles/pri-008-failure.md), [REQ-04](../docs/requirements.md#req-04) | Recovery settings tested with mocks | No company has a plan yet |
| <a id="obl-03"></a>OBL-03 | CPS 230 | Manage service providers, and send APRA the register each year | Chief risk officer | [POL-006](../policies/pol-006-service-providers.md), [STD-042.1](../standards/std-042-supplier-risk.md), [STD-042.2](../standards/std-042-supplier-risk.md), [REQ-05](../docs/requirements.md#req-05), [Risk 7](../risk/service-providers.md#7-service-providers) | Tested with mocks, for the exit plan on a request | No provider assessed, and no exit plan tested |
| <a id="obl-04"></a>OBL-04 | CPS 234 | Clear security roles, and a policy framework | CISO | [POL-001](../policies/pol-001-information-security.md) to [POL-007](../policies/pol-007-incident-response.md), [Roles](../docs/roles.md) | Designed | Eleven of the twelve policies are drafts |
| <a id="obl-05"></a>OBL-05 | CPS 234 | Classify information assets by how critical and sensitive they are | CISO | [POL-004](../policies/pol-004-data-handling.md), [Data 1](../docs/data.md#1-classes), [PRI-005](../principles/pri-005-data-owners.md), [STD-046.1](../standards/std-046-application-register.md) | Tested with mocks, for tags | The classes for Microsoft 365, ServiceNow and GitHub aren’t agreed yet |
| <a id="obl-06"></a>OBL-06 | CPS 234 | Controls that match the threat, at suppliers too | CISO | The 31 standards, and the 14 guardrails in landing-zones | Tested with mocks | None proven in a real cloud |
| <a id="obl-07"></a>OBL-07 | CPS 234 | Detect and respond to incidents, and test the plans every year | CISO | [POL-007](../policies/pol-007-incident-response.md), [STD-038.2](../standards/std-038-immutable-logging.md), [STD-040](../standards/std-040-incident-response.md) | Designed | No test of a plan is recorded |
| <a id="obl-08"></a>OBL-08 | CPS 234 | Test controls, with people who are independent | CISO | [Compliance 5](testing.md#5-testing) | Designed | No independent test is recorded |
| <a id="obl-09"></a>OBL-09 | CPS 220 | A risk strategy, a risk appetite and a yearly review | Chief risk officer | [POL-010](../policies/pol-010-risk-management.md), [Risk 1](../risk/strategy.md#1-strategy) and [2](../risk/appetite.md#2-appetite) | Designed | No board has approved them |
| <a id="obl-10"></a>OBL-10 | FAR | Name who’s accountable, and send the map and statements | Chief risk officer | [Compliance 4](accountability.md#4-accountability) | Designed | No statements, because the people are made up |
| <a id="obl-11"></a>OBL-11 | Privacy Act | Collect, use, protect and delete personal information properly, and say which decisions a computer makes or helps with | Privacy officer | [POL-009](../policies/pol-009-privacy.md), [POL-002](../policies/pol-002-responsible-ai.md), [STD-028](../standards/std-028-human-oversight.md), [POL-004](../policies/pol-004-data-handling.md), [STD-001](../standards/std-001-residency.md), [STD-007.1](../standards/std-007-data-retention.md), [STD-010.1](../standards/std-010-interfaces.md) to [STD-010.3](../standards/std-010-interfaces.md) | Tested with mocks, for location and separation | No customer privacy policy for any company |
| <a id="obl-13"></a>OBL-13 | Privacy Act | Assess a suspected data breach, and tell people | Privacy officer | [POL-007](../policies/pol-007-incident-response.md), [Incidents](../risk/incidents.md), [Compliance 3](deadlines.md#3-deadlines) | Designed | None in the design |
| <a id="obl-14"></a>OBL-14 | AML/CTF Act | A risk assessment, a program, reports on time and no tipping off | Reef Bank’s AML/CTF compliance officer | [POL-011](../policies/pol-011-financial-crime.md), aml-agents for alerts, [STD-010.2](../standards/std-010-interfaces.md) for tipping off | In aml-agents’ own doc | The bank’s own program and risk assessment aren’t written |
| <a id="obl-15"></a>OBL-15 | SOCI Act, and the Cyber Security Act | Report cyber incidents and any ransom payment | CISO | [POL-007](../policies/pol-007-incident-response.md), [Incidents](../risk/incidents.md), [Compliance 3](deadlines.md#3-deadlines) | Designed | None in the design. landing-zones’ runbook doesn’t point here yet |
| <a id="obl-17"></a>OBL-17 | Scams Prevention Framework, and its industry code made on 21 December 2026 | Prevent, detect, disrupt, report and respond to scams | Reef Bank’s chief executive | [POL-011](../policies/pol-011-financial-crime.md), [Scams](../designs/scams.md) | Designed | How scams get reported isn’t set yet, and nobody has said whether Reef Bank has joined the complaints authority for this |
| <a id="obl-18"></a>OBL-18 | Consumer Data Right | Share a customer’s data through set interfaces when they ask | Reef Bank’s chief executive | [Open banking](../designs/sharing.md) | Designed | No product is picked |
| <a id="obl-19"></a>OBL-19 | Corporations Act | Hold a licence, handle claims fairly and report breaches | Each company’s chief executive | [STD-028](../standards/std-028-human-oversight.md) for claims, [Compliance 3](deadlines.md#3-deadlines) | In travel-claims’ own doc | The licence arrangement with the underwriter isn’t written down |
| <a id="obl-20"></a>OBL-20 | Private Health Insurance Act | Run a health fund by the rules | Health Assist’s chief executive | [Hospitals and Medicare](../designs/hospitals.md), for claims and treatment data | Designed | The rest belongs in health-assist’s doc |
| <a id="obl-21"></a>OBL-21 | PCI DSS | Protect card numbers | CISO | [Card data](../designs/cards.md), the card marker in [Data 1](../docs/data.md#1-classes), [STD-003.1](../standards/std-003-encrypted-everywhere.md), [STD-009.1](../standards/std-009-company-isolation.md), [STD-019.2](../standards/std-019-private.md) | Designed | Nobody has said which kind of assessment the bank needs, or when one was last done |
| <a id="obl-22"></a>OBL-22 | National Consumer Credit Protection Act | Lend only what suits the customer: ask, check the answers, assess it, and give them the assessment if they ask | Reef Bank’s chief executive | [Lending](../designs/lending.md), [STD-028](../standards/std-028-human-oversight.md) | Designed | The checks in today’s lending system haven’t been compared with this |
| <a id="obl-23"></a>OBL-23 | RG 271, and the Private Health Insurance Act | Answer complaints on time, and tell customers who to go to next | Each company’s chief executive | [POL-012](../policies/pol-012-customer-care.md), [Compliance 3](deadlines.md#3-deadlines) | Designed | No company’s complaints process has been compared with it |
| <a id="obl-24"></a>OBL-24 | APS 910 | Be able to show APRA one view of each depositor, with everything they hold | Reef Bank’s chief executive | [Replacing core banking](../designs/core-banking.md) | Designed | Nobody has checked whether today’s core banking can do it |
| <a id="obl-25"></a>OBL-25 | CPS 190 and CPS 900 | A plan to recover from severe stress or leave a business in order, and help APRA plan for a failure | Chief risk officer | Outside this repo, with finance | None here | No plan is recorded. The systems part would come from [Risk 6](../risk/critical-operations.md#6-critical-operations) |
| <a id="obl-26"></a>OBL-26 | ASX Listing Rule 3.1 | Tell the market straight away about anything that would move the share price, a serious breach included | Group chief executive | [Incidents](../risk/incidents.md), [Compliance 3](deadlines.md#3-deadlines) | Designed | None in the design |
| <a id="obl-27"></a>OBL-27 | Disability Discrimination Act | Don’t shut out customers with disability | Each company’s chief executive | [STD-053](../standards/std-053-accessible.md), [POL-012](../policies/pol-012-customer-care.md) | Designed | No app or website has been tested |

OBL-12 joined [OBL-11](#obl-11) and OBL-16 joined [OBL-15](#obl-15) on 24 December 2026. Those two numbers aren’t used again. [One rule, followed to its proof](../docs/example.md) takes one duty from the law to its test.

## What’s next

The gaps to close in 2027, soonest first. The dates are a plan, and none has been agreed.

| By | Obligation | Next step | Who |
| --- | --- | --- | --- |
| 31 March 2027 | [OBL-17](#obl-17) | Confirm the bank has joined AFCA for scams, and write the policies due by 30 June | Reef Bank’s chief executive |
| 31 March 2027 | [OBL-01](#obl-01), [OBL-09](#obl-09) | Take the tolerance levels, the risk strategy and the appetite to each board | Chief risk officer |
| 31 March 2027 | [OBL-04](#obl-04) | Take the eleven draft policies to their approvers | Each policy’s owner |
| 30 April 2027 | [OBL-18](#obl-18) | Pick how open banking is run, before the 10 May change | Reef Bank’s chief executive |
| 30 June 2027 | [OBL-02](#obl-02) | Write each company’s [continuity plan](../templates/continuity-plan.md), then exercise it | Each company’s chief executive |
| 30 June 2027 | [OBL-14](#obl-14) | Write the bank’s risk assessment and program | AML/CTF compliance officer |
| 30 June 2027 | [OBL-07](#obl-07), [OBL-15](#obl-15) | Hold a practice ransomware incident with this repo’s guide | CISO |
| 30 June 2027 | [OBL-21](#obl-21) | Ask the bank’s card acquirer which assessment it needs | CISO |
| 30 June 2027 | [OBL-11](#obl-11), [OBL-23](#obl-23) | Write each customer privacy policy, and compare each complaints process with the rules | Privacy officer, and each company’s chief executive |
| 30 September 2027 | [OBL-03](#obl-03) | Assess the first five suppliers, and rehearse one exit | Chief risk officer |
| 30 September 2027 | [OBL-05](#obl-05), [OBL-06](#obl-06) | Check the [live systems](baseline.md) against the must rules | CISO |
| 30 September 2027 | [OBL-22](#obl-22), [OBL-24](#obl-24) | Compare today’s lending and core banking systems with the law | Heads of lending and banking operations |
| 30 September 2027 | [OBL-25](#obl-25) | Say who holds the recovery and exit plan, and link it to the critical operations | Chief risk officer |
| 31 December 2027 | [OBL-08](#obl-08) | The first independent test of the controls | CISO, with an outside specialist |
| 31 December 2027 | [OBL-19](#obl-19), [OBL-27](#obl-27) | Write down the licence arrangement, and test every customer app for accessibility | UnderCover’s chief executive, and each app’s owner |

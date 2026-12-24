# Requirements

Eleven things every platform and solution has to meet, each traced from a risk ([Risk 4](../risk/risks.md#4-risks)) or a goal ([Context 2](context.md#2-drivers)) to the control that meets it and the test that proves it. This table and the one in [section 1](#1-coverage) are the group’s requirements traceability matrix, which links each requirement to its reason, its control and its test. A project’s own doc points to these by number and adds its own.

| ID | Requirement | Control | Owner | Evidence |
| --- | --- | --- | --- | --- |
| <a id="req-01"></a>[REQ-01](#req-01) | One company can’t reach another’s data without an approved interface | Company code, network split and data perimeter | Chief information security officer (CISO) | Tested with mocks |
| <a id="req-02"></a>[REQ-02](#req-02) | Confidential and Restricted data stays in Sydney and Melbourne | GR-01 and GR-08 | Head of cloud | Tested with mocks |
| <a id="req-03"></a>[REQ-03](#req-03) | Only trusted identities and networks reach customer data, and it’s never public | GR-02, GR-03, GR-09 and GR-12 | CISO | Tested with mocks |
| <a id="req-04"></a>[REQ-04](#req-04) | Each workload is back within its tier’s time, and each critical operation stays inside its company’s tolerance levels | Recovery tiers ([Technology 3](technology.md#3-recovery-tiers)) and a second region | Each company’s chief executive | Tested with mocks for the recovery settings, designed for the recovery time |
| <a id="req-05"></a>[REQ-05](#req-05) | A critical workload on a material service provider has a tested exit plan | The platform’s placement rules | Each company’s chief executive | Tested with mocks for the plan on the request, up to each app to rehearse it |
| <a id="req-06"></a>[REQ-06](#req-06) | Trouble in one company can be cut off without touching the others | Accounts per app, and a key area per company | CISO | Tested with mocks |
| <a id="req-07"></a>[REQ-07](#req-07) | Only approved AI models are used, and a person decides anything material | GR-13 and the AI rules ([POL-002](../policies/pol-002-responsible-ai.md), [AI standards](standards.md#ai)) | Head of cloud for the models, each company for the decisions | Tested with mocks for the model, up to each app for the person |
| <a id="req-08"></a>[REQ-08](#req-08) | Every agent has its own identity and can be stopped | An identity for each agent, and a kill switch for each team | Head of cloud | Tested with mocks |
| <a id="req-09"></a>[REQ-09](#req-09) | Every change has a reason, an approver and a pipeline run | GR-05 and the change flow | Head of cloud | Tested with mocks |
| <a id="req-10"></a>[REQ-10](#req-10) | Logs are complete, locked and kept for seven years | GR-06 and retention ([Data 2](data.md#2-retention)) | CISO | Tested with mocks |
| <a id="req-11"></a>[REQ-11](#req-11) | Every account stays inside its monthly budget, and someone acts on each alert | A budget with alerts on each account ([STD-046.2](../standards/std-046-application-register.md)) | Head of cloud | Designed |

The GR numbers are the platform’s [guardrails](https://github.com/euginevd/landing-zones/blob/main/docs/standards/guardrails.md), which block or flag anything outside policy: allowed regions (GR-01), no direct internet (GR-02), no public storage (GR-03), only the pipeline writes (GR-05), logs can’t be turned off (GR-06), customer data stays in Australia (GR-08), no long-lived keys (GR-09), trusted identities and networks only (GR-12) and approved AI models only (GR-13).

The evidence levels are explained in [Assurance 2](assurance.md#2-evidence-levels).

## 1. Coverage

A design is checked against rules, so each requirement has at least one that a reviewer can hold a design to. The table also has the risk or goal behind it, and the test that proves it:

| Requirement | Risk or goal | Proved by | Rules that check it |
| --- | --- | --- | --- |
| [REQ-01](#req-01) | [RISK-01](../risk/risks.md#risk-01) Customer data mixed between companies | One company’s role is refused by another’s storage | [STD-009](../standards/std-009-company-isolation.md) and [STD-010](../standards/std-010-interfaces.md) |
| [REQ-02](#req-02) | [RISK-01](../risk/risks.md#risk-01) Customer data leaked | A resource in any other region is refused | [STD-001](../standards/std-001-residency.md) |
| [REQ-03](#req-03) | [RISK-01](../risk/risks.md#risk-01) Customer data stolen, [RISK-09](../risk/risks.md#risk-09) cyber attack | Public storage, a long-lived key and an outside identity are all refused | [STD-013](../standards/std-013-sign-on.md), [STD-014](../standards/std-014-read-only.md), [STD-015](../standards/std-015-credentials.md), [STD-018](../standards/std-018-trusted-access.md), [STD-019](../standards/std-019-private.md), [STD-049](../standards/std-049-vulnerability-management.md) and [STD-054](../standards/std-054-secure-settings.md) |
| [REQ-04](#req-04) | [RISK-02](../risk/risks.md#risk-02) Service outages, [RISK-09](../risk/risks.md#risk-09) cyber attack, [RISK-10](../risk/risks.md#risk-10) ageing systems | A dated recovery test | [PRI-008](../principles/pri-008-failure.md) and [STD-041](../standards/std-041-immutable-backups.md) |
| [REQ-05](#req-05) | [RISK-03](../risk/risks.md#risk-03) Third parties | The plan and its test date on the request | [STD-042.2](../standards/std-042-supplier-risk.md) |
| [REQ-06](#req-06) | [RISK-04](../risk/risks.md#risk-04) Contagion | One company’s keys are revoked and the others keep working | [STD-003.2](../standards/std-003-encrypted-everywhere.md) and [STD-009.1](../standards/std-009-company-isolation.md) |
| [REQ-07](#req-07) | [RISK-05](../risk/risks.md#risk-05) Model risk, [RISK-08](../risk/risks.md#risk-08) unfair treatment | An unapproved model is refused, and each app’s decision records | [STD-028](../standards/std-028-human-oversight.md), [STD-029.1](../standards/std-029-approved-models.md), [STD-031](../standards/std-031-agent-evaluation.md) and [STD-036](../standards/std-036-prompt-injection.md) |
| [REQ-08](#req-08) | [RISK-05](../risk/risks.md#risk-05) Model risk | Kill switch test | [STD-033.1](../standards/std-033-agent-traceability.md) and [STD-035](../standards/std-035-kill-switch.md) |
| [REQ-09](#req-09) | [RISK-06](../risk/risks.md#risk-06) Clean record with regulators | A change by hand is refused or flagged | [STD-022.1](../standards/std-022-change-control.md) |
| [REQ-10](#req-10) | [RISK-06](../risk/risks.md#risk-06) Clean record with regulators, [RISK-09](../risk/risks.md#risk-09) cyber attack | Turning a log off is refused | [STD-038.1](../standards/std-038-immutable-logging.md) |
| [REQ-11](#req-11) | Lower cost to serve | An alert that reached its owner | [STD-046.2](../standards/std-046-application-register.md) |

The two tables work in both directions. Every requirement needs a control and a test, and every control needs a requirement or a rule behind it. This is where the group stands today:

- **Requirements with no control or test:** none. All 11 have both, though no test has run in a real cloud yet.
- **Controls with no reason:** none. Nine of the platform’s 14 guardrails are in the table. The other five answer a standard: our own keys (GR-04, [STD-003.2](../standards/std-003-encrypted-everywhere.md)), required tags (GR-07, [STD-046.1](../standards/std-046-application-register.md)), encryption in transit (GR-10, [STD-003.1](../standards/std-003-encrypted-everywhere.md)), approved services (GR-11, [STD-042.1](../standards/std-042-supplier-risk.md)) and backups (GR-14, [STD-041](../standards/std-041-immutable-backups.md)).
- **Needs with no requirement:** none. [REQ-11](#req-11) covers the last one, that security has to be affordable ([Security 3.1](security.md#31-traceability)).

Each solution’s evidence table covers all 11 requirements. The check is repeated at each design review and in the monthly health check ([Assurance 6](assurance.md#6-health-check)).

## 2. Impact assessment

An impact assessment lists what depends on something before it changes. Every change to something shared needs one, and it goes on the change’s issue or pull request. Start with what points straight to it, then what points to those, and stop when nothing new turns up.

| If this changes | Look at |
| --- | --- |
| A principle or a requirement | The controls and tests that meet it, and each project’s exceptions |
| A guardrail or a group standard | The requirements it meets, every company on the platform, and any exception to it |
| A law or a policy | Its obligations, the standards it lists, and any exception to them |
| A tool or an AI model | Every project that uses it, with its tests, evaluations and exit plan |
| A decision | Every record that cites it, and anything built on it |
| An interface between companies | Both companies, the consent, the logs and the sign-off |

*Example only:* the bank’s account check starts giving a reason with its answer. That touches its design and tests ([Account check](../designs/account-check.md)), the decision to answer only yes or no ([DEC-01](../decisions/dec-01-bank-answers.md)), both reviews ([Assurance 4.1](assurance.md#41-example-review)) and [REQ-01](#req-01). The sign-off also comes back early, because the design has changed ([Risk 3.1](../risk/strategy.md#31-sign-off)).

## 3. Non-functional

How well every system has to work. These are the group’s minimums. Each solution sets its own figures in its doc, under Business 3, and can only be stricter.

| Quality | Group minimum | Set in |
| --- | --- | --- |
| Speed | No group number. Each solution sets a target its users would notice, and measures it | Each solution, Business 3 |
| Availability and recovery | Back inside its recovery tier’s time, proved by a dated test | [Technology 3](technology.md#3-recovery-tiers) |
| Security | [REQ-01](#req-01) to [REQ-03](#req-03) and [REQ-06](#req-06) to [REQ-10](#req-10) | The table above |
| Location | Confidential and Restricted data stays in Sydney and Melbourne | [Data 1](data.md#1-classes) |
| Records | Security logs are kept for seven years, and each app sets its own business records | [Data 2](data.md#2-retention) |
| Traceability | One trace ID from request to result, for every AI agent | [AI standards](standards.md#ai) |
| Cost | A monthly budget for each account, with alerts | [landing-zones, cost standard](https://github.com/euginevd/landing-zones/blob/main/docs/standards/cost.md) |
| Change | Every change can be reviewed, repeated and undone | [Vision 1](vision.md#1-principles) |

# Testing and evidence

## 5. Testing

How the group knows its controls work, and how often each one is tested over a year. No full year has been run yet, and no test has a result. The dates are a plan, like [the 2027 plan](plan.md). These have no test yet, and the plan has a date for picking one: [STD-002](../standards/std-002-ai-class.md), [STD-005](../standards/std-005-test-data.md), [STD-006](../standards/std-006-data-loss.md), [STD-007](../standards/std-007-data-retention.md), [STD-033](../standards/std-033-agent-traceability.md), [STD-046](../standards/std-046-application-register.md), [STD-051](../standards/std-051-apis.md) and [STD-052](../standards/std-052-switch-off.md).

| What | Rule | How it’s tested | How often | Who tests | Next due | Last result |
| --- | --- | --- | --- | --- | --- | --- |
| Guardrails | [STD-022](../standards/std-022-change-control.md), [STD-024](../standards/std-024-supply-chain.md) | Tests, including an insecure sample each one must catch | Every change | The pipeline | Every change |  |
| Live settings | [STD-001](../standards/std-001-residency.md), [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-019](../standards/std-019-private.md), [STD-054](../standards/std-054-secure-settings.md) | Each cloud’s own security service, and a check for changes made outside the pipeline | Weekly | Platform team | Once the platform is on |  |
| Settings outside the clouds | [STD-054.3](../standards/std-054-secure-settings.md) | Servers, laptops, network devices and bought services compared with the approved settings | Monthly | Each one’s owner, with security operations checking a sample | 31 May 2027 |  |
| Exceptions, sign-offs and reviews | [Risk 5](../risk/exceptions.md) | The health check lists any that are late ([Assurance 6](../docs/assurance.md#6-health-check)) | Monthly | Enterprise architect | 31 January 2027 |  |
| Security holes | [STD-049](../standards/std-049-vulnerability-management.md) | The last scan, against the fix times | Monthly | Security operations | 31 March 2027 |  |
| A person decides | [STD-028](../standards/std-028-human-oversight.md) | A sample of decisions, to see that a person made each one | Every quarter | Model risk | 30 June 2027 |  |
| People’s access | [STD-013](../standards/std-013-sign-on.md), [STD-014](../standards/std-014-read-only.md) | Managers review it | Every quarter | Managers | 30 April 2027 |  |
| Recovery | [PRI-008](../principles/pri-008-failure.md) | Dated tests | Twice a year for Critical, yearly for the rest | Each app’s team | 30 June 2027 |  |
| Recovery after ransomware | [STD-041](../standards/std-041-immutable-backups.md) | One critical system restored somewhere clean, from a locked copy | Yearly | Platform team, with the system’s owner | 30 September 2027 |  |
| Microsoft 365, ServiceNow and GitHub backups | [STD-041](../standards/std-041-immutable-backups.md) | One of each restored | Yearly | Platform team | 30 June 2027 |  |
| AI agents | [STD-031](../standards/std-031-agent-evaluation.md), [STD-036](../standards/std-036-prompt-injection.md) | Evaluated and red-teamed | Before release | Each app’s team, then model risk | Before the first one goes live |  |
| AI systems in use | [STD-026](../standards/std-026-agent-ownership.md), [STD-029](../standards/std-029-approved-models.md) | A fresh look by the model risk committee | Every six months if rated High, yearly if not | Model risk | 28 February 2027 |  |
| Kill switch | [STD-035](../standards/std-035-kill-switch.md) | Used for real, in test | Yearly, and after a major change | Platform team | Once the platform is on |  |
| Incident response plans | [STD-040](../standards/std-040-incident-response.md) | A practice incident | Yearly | CISO, with each company | 30 June 2027 |  |
| Alert rules | [STD-038](../standards/std-038-immutable-logging.md) | Each one is set off on purpose ([Monitoring](../platforms/monitoring.md)) | Twice a year | Security operations | 30 June 2027 |  |
| Continuity plans | [POL-008](../policies/pol-008-business-continuity.md) | A severe event that could really happen | Yearly | Each company, with internal audit checking the plan and the test | 30 June 2027 |  |
| Exit plans for critical workloads | [STD-042.2](../standards/std-042-supplier-risk.md) | Rehearsed | Yearly | Each app’s team | 30 September 2027 |  |
| Suppliers’ controls | [STD-042.1](../standards/std-042-supplier-risk.md) | Their own independent reports, and a test of our own for the critical ones | Yearly | Each supplier’s owner, then risk | 31 March 2027 |  |
| Data centres, offices and branches | [POL-003](../policies/pol-003-access-control.md) | Someone tries to get in who shouldn’t, and the visitor records are checked | Yearly | Internal audit | 30 September 2027 |  |
| Checks on new staff | [POL-003](../policies/pol-003-access-control.md) | A sample of joiners, to see each check was done before they started | Yearly | Internal audit | 30 September 2027 |  |
| Interfaces between companies | [STD-010](../standards/std-010-interfaces.md) | Reviewed for whether they’re still needed | Yearly | The interface’s owner | 30 September 2027 |  |
| Security controls, design and operation | [STD-009](../standards/std-009-company-isolation.md), [STD-015](../standards/std-015-credentials.md), [STD-018](../standards/std-018-trusted-access.md) | An independent specialist tests a sample | Yearly | Someone who didn’t build them. Internal audit reviews the result, suppliers’ controls included | 30 September 2027 |  |
| Anything customers can reach | [STD-013.2](../standards/std-013-sign-on.md), [STD-019](../standards/std-019-private.md) | A penetration test, where a specialist tries to break in | Before a new one goes live, then yearly | An outside tester | 30 April 2027 |  |
| Customer apps | [STD-053](../standards/std-053-accessible.md) | Tested for accessibility | Yearly | Each app’s owner | 31 December 2027 |  |
| Staff, on spotting an attack | [POL-005.7](../policies/pol-005-acceptable-use.md) | Security training, with practice phishing emails | On joining, then yearly. Practice emails run in between | CISO’s team, with the head of people | 30 June 2027 |  |
| This plan, the policies, the standards and the risk approach | [POL-010](../policies/pol-010-risk-management.md) | Reviewed | Yearly | Internal audit | 19 December 2027 |  |

**Attack exercises:** the Council of Financial Regulators invites some financial institutions to [CORIE](https://cfr.gov.au/publications/policy-statements-and-other-reports/2022/revised-corie-framework-rollout/cyber-operational-resilience-intelligence-led-exercises-corie-framework.html), where testers copy real attackers. Nobody has said whether Reef Bank expects one.

A test that fails goes to the control’s owner. If it can’t be fixed in time, the board hears about it, and APRA may need to ([Compliance 3](deadlines.md#3-deadlines)).

## 6. Evidence

What an auditor would ask for, and where it lives. This repo points to evidence and doesn’t copy it.

| Evidence | Where |
| --- | --- |
| Policies, standards and their history | This repo, with every version in Git |
| Which guardrail meets which clause | [The control matrix](https://github.com/euginevd/landing-zones/blob/main/docs/standards/control-matrix.md) in landing-zones |
| Guardrail and recovery tests | landing-zones |
| Each agent’s evaluations, red team results and release records | Each solution’s repo |
| Signed designs | arch-desk |
| Access reviews, changes, incidents and assets | ServiceNow and SailPoint |
| Logs | The locked archive, for seven years |

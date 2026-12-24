# Policies

Nine policies say what the group commits to, whichever company or project it’s for. Eugine agreed to the first eight on 24 December 2026, by name. Their words, owners, approvers and dates are *proposed*, and so is the ninth, privacy. The 12 clauses of the first one are already in use.

![Every policy is made real by a standard, a design and proof](../docs/images/library.svg)

## 1. Order

Each layer answers to the one above it. A rule is written once, at the highest layer that needs it.

| Layer | What it says | Who approves it | Where it is |
| --- | --- | --- | --- |
| Policy | What the group commits to, and why | The group board, or the executive it names | This folder |
| Standard | A rule that a design or a system can pass or fail | The owner on its file | [Standards](../docs/standards.md) |
| Procedure | The steps someone follows | The team that does the work | The repo that does the work, such as the runbooks in landing-zones |

In landing-zones, a folder called policies/ holds code that enforces rules in the cloud. Here it holds the documents.

## 2. Register

| ID | Policy | Owner | Approver | Version | Status | Next review |
| --- | --- | --- | --- | --- | --- | --- |
| [POL-001](pol-001-information-security.md) | Information security | Chief information security officer (CISO) | Group board | 3.2 | In use. No approval date is recorded | 19 December 2027 |
| [POL-002](pol-002-responsible-ai.md) | Responsible AI | Chief risk officer | Group board | 0.1 | Draft | 24 December 2027 |
| [POL-003](pol-003-access-control.md) | Access control | CISO | Chief information officer | 0.1 | Draft | 24 December 2027 |
| [POL-004](pol-004-data-classification-and-handling.md) | Data classification and handling | CISO | Chief risk officer | 0.1 | Draft | 24 December 2027 |
| [POL-005](pol-005-acceptable-use.md) | Acceptable use | CISO | Group chief executive | 0.1 | Draft | 24 December 2027 |
| [POL-006](pol-006-service-providers.md) | Service providers | Chief risk officer | Group board | 0.1 | Draft | 24 December 2027 |
| [POL-007](pol-007-incident-response.md) | Incident response | CISO | Chief risk officer | 0.1 | Draft | 24 December 2027 |
| [POL-008](pol-008-business-continuity.md) | Business continuity | Chief risk officer | Group board | 0.1 | Draft | 24 December 2027 |
| [POL-009](pol-009-privacy.md) | Privacy | Privacy officer | Group chief executive | 0.1 | Draft | 24 December 2027 |

- **Who has to approve:** the Australian Prudential Regulation Authority (APRA) wants the board to approve the service provider policy and the business continuity plan (CPS 230). It holds the board responsible for information security (CPS 234). The rest are the group’s choice.
- **Each company:** its own board adopts these, and can only be stricter.
- **Review:** every year, and after a major incident or a change in the law. Before one changes, an impact assessment lists what depends on it ([Requirements 2](../docs/requirements.md#2-impact-assessment)).
- **Draft:** a draft approves nothing. No board has met, because the group is made up.

## 3. Format

Every policy is one page, with the same parts. The format is *proposed*:

```
---
id: POL-003
name: Access control
owner: Chief information security officer
approver: Chief information officer
version: 0.1
status: draft
approved-on:
review-by: 2027-12-24
---

Purpose: one or two sentences.
Covers: who and what.
We commit to: numbered clauses.
Answers to: the rules in compliance/ that it meets.
Standards: a link to its row in the README.
```

- **ID:** POL and three digits. It never changes, and is never used twice.
- **Clauses:** numbered, so a standard or an auditor can point to one, such as [POL-003.2](pol-003-access-control.md).
- **No repeats:** a policy never sets a number, a tool or a setting. A standard does.
- **Exceptions:** all of them go through [Risk 5](../risk/exceptions.md#5-exceptions).

## 13. Coverage

The policy each standard puts into practice. Every one of the 50 has one, apart from the last two.

| Policy | Standards under it |
| --- | --- |
| <a id="pol-001"></a>[POL-001](pol-001-information-security.md) Information security | [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-004](../standards/std-004-group-held-encryption-keys.md), [STD-009](../standards/std-009-company-isolation.md), [STD-019](../standards/std-019-private-by-default.md) to [STD-025](../standards/std-025-coding-agents-never-merge.md), [STD-038](../standards/std-038-immutable-logging.md), [STD-045](../standards/std-045-post-quantum-in-time.md), [STD-046](../standards/std-046-application-register.md), [STD-049](../standards/std-049-vulnerability-management.md) |
| <a id="pol-002"></a>[POL-002](pol-002-responsible-ai.md) Responsible AI | [STD-026](../standards/std-026-agent-ownership.md) to [STD-037](../standards/std-037-tool-restriction.md) |
| <a id="pol-003"></a>[POL-003](pol-003-access-control.md) Access control | [STD-013](../standards/std-013-single-sign-on.md) to [STD-018](../standards/std-018-trusted-access-only.md) |
| <a id="pol-004"></a>[POL-004](pol-004-data-classification-and-handling.md) Data classification and handling | [STD-001](../standards/std-001-customer-data-stays-in-australia.md), [STD-002](../standards/std-002-ai-data-keeps-its-class.md), [STD-005](../standards/std-005-no-real-data-in-testing.md) to [STD-008](../standards/std-008-short-agent-memory.md) |
| <a id="pol-005"></a>[POL-005](pol-005-acceptable-use.md) Acceptable use | [STD-050](../standards/std-050-managed-devices.md), for laptops and phones. The rest is about how people behave, which a design can’t pass or fail |
| <a id="pol-006"></a>[POL-006](pol-006-service-providers.md) Service providers | [STD-042](../standards/std-042-third-party-risk-assessment.md) to [STD-044](../standards/std-044-no-training-on-our-content.md) |
| <a id="pol-007"></a>[POL-007](pol-007-incident-response.md) Incident response | [STD-039](../standards/std-039-central-monitoring.md), [STD-040](../standards/std-040-incident-response.md) |
| <a id="pol-008"></a>[POL-008](pol-008-business-continuity.md) Business continuity | [STD-041](../standards/std-041-immutable-backups.md), with [PRI-008](../principles/pri-008-design-for-failure.md) for recovery |
| <a id="pol-009"></a>[POL-009](pol-009-privacy.md) Privacy | [STD-010](../standards/std-010-approved-interfaces-only.md) to [STD-012](../standards/std-012-restricted-group-access.md) |
| No policy | [STD-047](../standards/std-047-budget.md) Budget answers [REQ-11](../docs/requirements.md#req-11). [STD-048](../standards/std-048-speed-target.md) Speed target is a group minimum ([Requirements 3](../docs/requirements.md#3-non-functional)) |

The eight principles sit beside the policies, because they guide design and not behaviour. The architecture review board owns them ([Vision 1](../docs/vision.md#1-principles)).

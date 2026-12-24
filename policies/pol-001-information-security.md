---
id: POL-001
name: Information security
owner: Chief information security officer
approver: Group board
version: 3.2
status: in use
approved-on:
review-by: 2027-12-19
---

Purpose: customers trust the group with their money and their health details, and this is how it keeps them safe.

Covers: all information and systems in every company, and any supplier that holds them.

We commit to:

1. **Ownership.** Every information asset has a named owner accountable for its classification and protection.
2. **Classification.** Information is classified as public, internal, confidential or restricted. Customer information is restricted.
3. **Residency.** Restricted information is stored and processed in Australia only.
4. **Access.** Access is granted on least privilege through the corporate identity provider, reviewed every quarter, and removed when no longer needed. Privileged access is time-bound, approved and recorded.
5. **Authentication.** People use phishing-resistant multi-factor authentication. Systems use short-lived credentials; long-lived secrets are not permitted.
6. **Change.** Changes to production systems are reviewed, approved, traceable to a reason, and recorded.
7. **Encryption.** Information is encrypted at rest with keys the group controls, and in transit with current TLS. Restricted information uses keys held in the group’s HSMs.
8. **Logging.** Security-relevant events are logged centrally, protected from alteration, and kept for seven years.
9. **Resilience.** Critical services have tested recovery within Australia, matched to their business impact.
10. **Third parties.** Material service providers are risk-assessed before use and have a tested exit plan.
11. **Vulnerabilities.** Systems are scanned and patched within the timeframes the group sets by risk, following ASD Essentials.
12. **Exceptions.** Exceptions are approved by the asset owner and security, recorded, and expire.

Answers to: [CPS 234](../compliance/rules.md#1-rules).

Risks: [RISK-01](../risk/risks.md#risk-01), [RISK-04](../risk/risks.md#risk-04) and [RISK-09](../risk/risks.md#risk-09)

Standards: [STD-003](../standards/std-003-encrypted-everywhere.md), [STD-009](../standards/std-009-company-isolation.md), [STD-019](../standards/std-019-private.md), [STD-022](../standards/std-022-change-control.md), [STD-024](../standards/std-024-supply-chain.md), [STD-038](../standards/std-038-immutable-logging.md), [STD-046](../standards/std-046-application-register.md), [STD-049](../standards/std-049-vulnerability-management.md), [STD-051](../standards/std-051-apis.md), [STD-052](../standards/std-052-switch-off.md) and [STD-054](../standards/std-054-secure-settings.md)

These are the 12 clauses that were in landing-zones, word for word.

*TLS is Transport Layer Security, which encrypts data as it travels. HSMs are hardware security modules, which hold keys. ASD Essentials is the Australian Signals Directorate’s baseline for enterprise systems.*

Five things to know when reading it:

- **Clause 3 is the minimum.** [STD-001](../standards/std-001-residency.md) goes further, and keeps Confidential data in Sydney and Melbourne too.
- **Clause 7 isn’t met on Azure yet.** Those keys are imported, so they live inside Azure ([GEX-03](../risk/exceptions.md#gex-03)). Nobody has shown it for Microsoft 365, the contact centre or Health Assist’s bought systems either ([GEX-20](../risk/exceptions.md#gex-20)).
- **Clause 7 asks for more than the standard.** It wants the group’s keys on everything stored, and [STD-003.2](../standards/std-003-encrypted-everywhere.md) asks for them on Restricted data only. The board settles which when it sees this policy.
- **Clause 11’s timeframes** are in [STD-049](../standards/std-049-vulnerability-management.md), and [ASD Essentials](../compliance/essentials.md) shows how the rules line up with ASD Essentials.
- **Clause 12 is shorter than the process.** [Risk 5](../risk/exceptions.md#5-exceptions) has the rule’s owner approve an exception. The board settles the wording when it sees this policy.

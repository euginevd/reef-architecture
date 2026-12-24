# Standards

The rules every company and project follows, security included. [Requirements 1](requirements.md#1-coverage) says which rules check each requirement, and [Policies 13](../policies/README.md#13-coverage) says which policy each one puts into practice. Sections 1 to 9 are the group’s nine sets of security rules. CISO is short for chief information security officer.

A must rule holds up a design until it’s fixed or has an exception ([Risk 5](../risk/exceptions.md#5-exceptions)). A should rule can wait, with a condition and a date.

The rules are the group’s own. [What’s still proposed](proposed.md) lists the parts that keep that mark.

| Section | Standards | Owner |
| --- | --- | --- |
| <a id="standards-1"></a>1. Data and keys | [STD-001 Customer data stays in Australia](../standards/std-001-customer-data-stays-in-australia.md)<br>[STD-002 AI data keeps its class](../standards/std-002-ai-data-keeps-its-class.md)<br>[STD-003 Encrypted everywhere](../standards/std-003-encrypted-everywhere.md)<br>[STD-004 Group-held encryption keys](../standards/std-004-group-held-encryption-keys.md)<br>[STD-005 No real data in testing](../standards/std-005-no-real-data-in-testing.md)<br>[STD-006 Data loss prevention](../standards/std-006-data-loss-prevention.md)<br>[STD-007 Data retention](../standards/std-007-data-retention.md)<br>[STD-008 Short agent memory](../standards/std-008-short-agent-memory.md) | CISO |
| <a id="standards-2"></a>2. Separation | [STD-009 Company isolation](../standards/std-009-company-isolation.md)<br>[STD-010 Approved interfaces only](../standards/std-010-approved-interfaces-only.md)<br>[STD-011 Prohibited data sharing](../standards/std-011-prohibited-data-sharing.md)<br>[STD-012 Restricted group access](../standards/std-012-restricted-group-access.md) | CISO |
| <a id="standards-3"></a>3. Identity | [STD-013 Single sign-on](../standards/std-013-single-sign-on.md)<br>[STD-014 Read-only access](../standards/std-014-read-only-access.md)<br>[STD-015 No long-lived keys](../standards/std-015-no-long-lived-keys.md)<br>[STD-016 Least privilege](../standards/std-016-least-privilege.md)<br>[STD-017 Emergency access](../standards/std-017-emergency-access.md)<br>[STD-018 Trusted access only](../standards/std-018-trusted-access-only.md)<br>[STD-050 Managed devices](../standards/std-050-managed-devices.md) | CISO |
| <a id="standards-4"></a>4. Network | [STD-019 Private by default](../standards/std-019-private-by-default.md)<br>[STD-020 Central ingress and egress](../standards/std-020-central-ingress-and-egress.md)<br>[STD-021 Environment separation](../standards/std-021-environment-separation.md) | CISO |
| <a id="standards-5"></a>5. Delivery | [STD-022 Change control](../standards/std-022-change-control.md)<br>[STD-023 Checked before merge](../standards/std-023-checked-before-merge.md)<br>[STD-024 Software supply chain](../standards/std-024-software-supply-chain.md)<br>[STD-025 Coding agents never merge](../standards/std-025-coding-agents-never-merge.md) | CISO |
| <a id="standards-6"></a>6. AI agents | [STD-026 Agent ownership](../standards/std-026-agent-ownership.md)<br>[STD-027 Agent inventory](../standards/std-027-agent-inventory.md)<br>[STD-028 Human oversight](../standards/std-028-human-oversight.md)<br>[STD-029 Approved models only](../standards/std-029-approved-models-only.md)<br>[STD-030 Data minimisation](../standards/std-030-data-minimisation.md)<br>[STD-031 Agent evaluation](../standards/std-031-agent-evaluation.md)<br>[STD-032 Fairness testing](../standards/std-032-fairness-testing.md)<br>[STD-033 Agent traceability](../standards/std-033-agent-traceability.md)<br>[STD-034 Agent identity](../standards/std-034-agent-identity.md)<br>[STD-035 Agent kill switch](../standards/std-035-agent-kill-switch.md)<br>[STD-036 Prompt injection defence](../standards/std-036-prompt-injection-defence.md)<br>[STD-037 Tool restriction](../standards/std-037-tool-restriction.md) | Chief risk officer for [STD-026](../standards/std-026-agent-ownership.md) to [STD-035](../standards/std-035-agent-kill-switch.md), and CISO for the last two |
| <a id="standards-7"></a>7. Detection and recovery | [STD-038 Immutable logging](../standards/std-038-immutable-logging.md)<br>[STD-039 Central monitoring](../standards/std-039-central-monitoring.md)<br>[STD-040 Incident response](../standards/std-040-incident-response.md)<br>[STD-041 Immutable backups](../standards/std-041-immutable-backups.md)<br>[STD-049 Vulnerability management](../standards/std-049-vulnerability-management.md) | CISO |
| <a id="standards-8"></a>8. Suppliers | [STD-042 Third-party risk assessment](../standards/std-042-third-party-risk-assessment.md)<br>[STD-043 Exit planning](../standards/std-043-exit-planning.md)<br>[STD-044 No training on our content](../standards/std-044-no-training-on-our-content.md) | CISO |
| <a id="standards-9"></a>9. Crypto readiness | [STD-045 Post-quantum in time](../standards/std-045-post-quantum-in-time.md) | CISO |
| <a id="standards-10"></a>10. Running | [STD-046 Application register](../standards/std-046-application-register.md)<br>[STD-047 Budget](../standards/std-047-budget.md)<br>[STD-048 Speed target](../standards/std-048-speed-target.md) | Architecture review board |

- **Separation:** the platform is shared. Customer data stays with the company that holds it, as if the others were outside the group.
- **AI agents:** the first ten put the group’s AI policy into practice ([POL-002](../policies/pol-002-responsible-ai.md)). The last two are security rules on top of it.
- **Crypto readiness:** post-quantum cryptography uses algorithms that future quantum computers can’t break. The Australian Signals Directorate (ASD) advises moving off traditional public-key cryptography by the end of 2030.
- **Not repeated here:** what the principles already cover. That’s an owner, a company and a class for every data set ([PRI-005](../principles/pri-005-business-owns-its-data.md)), the group’s own tools ([PRI-004](../principles/pri-004-reuse-before-new.md)), everything as code ([PRI-006](../principles/pri-006-everything-as-code.md)) and a tested recovery tier ([PRI-008](../principles/pri-008-design-for-failure.md)).

## Fix times

How fast a known security hole has to be fixed ([STD-049](../standards/std-049-vulnerability-management.md)). The shortest time that fits is the one that counts.

| The hole | Fixed within |
| --- | --- |
| Critical, or being attacked | 48 hours |
| On anything that faces the internet | Two weeks |
| Everything else | A month |

The clock starts when a fix is available (*proposed*). If there isn’t one yet, something else has to lower the risk in the same time.

**How it compares:** the Australian Signals Directorate’s [Essentials for enterprise IT](https://www.cyber.gov.au/sites/default/files/2026-10/ASD%20Essentials%20for%20enterprise%20IT.pdf) lets each organisation set its own times by risk, so these fit. Its [December 2026 manual](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management), written for government systems, is faster in places: 24 hours when a system is being attacked, or faces the internet and has a known way in, seven days for the other holes that face the internet, and two weeks for the rest.

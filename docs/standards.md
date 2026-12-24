# Standards

The 31 standards and 12 patterns every company and project follows, security included. A standard is a rule a design has to meet. A pattern is the approved way to solve one problem, and it links to the standards it meets.

- **Must:** holds up a design until it’s fixed or has an exception ([Risk 5](../risk/exceptions.md#5-exceptions)).
- **Should:** can wait, with a condition and a date.
- **Parts:** many standards have numbered parts, each with its own must or should. [STD-003.2](../standards/std-003-encrypted-everywhere.md) means part 2 of STD-003.
- **Reviewed:** every year, and after a major incident or a change in the law. Before one changes, an impact assessment lists what depends on it ([Requirements 2](requirements.md#2-impact-assessment)).

Each policy lists the standards under it, and [Requirements 1](requirements.md#1-coverage) says which rules check each requirement. CISO is short for chief information security officer.

## Standards

| Group | Standards | Owner |
| --- | --- | --- |
| <a id="security"></a>Security | [STD-003 Encryption and keys](../standards/std-003-encrypted-everywhere.md)<br>[STD-009 Companies and environments kept apart](../standards/std-009-company-isolation.md)<br>[STD-013 Sign-in](../standards/std-013-sign-on.md)<br>[STD-014 Privileged access](../standards/std-014-read-only.md)<br>[STD-015 No long-lived keys](../standards/std-015-credentials.md)<br>[STD-018 Trusted networks and devices](../standards/std-018-trusted-access.md)<br>[STD-019 Private by default, one way in and out](../standards/std-019-private.md)<br>[STD-038 Logging and monitoring](../standards/std-038-immutable-logging.md)<br>[STD-049 Vulnerability management](../standards/std-049-vulnerability-management.md) | CISO |
| <a id="integration"></a>Integration | [STD-010 Sharing inside the group](../standards/std-010-interfaces.md)<br>[STD-051 Every API has an owner](../standards/std-051-apis.md) | CISO for [STD-010](../standards/std-010-interfaces.md), and the architecture review board for [STD-051](../standards/std-051-apis.md) |
| <a id="customers"></a>Customers | [STD-053 Usable by everyone](../standards/std-053-accessible.md) | Architecture review board |
| <a id="data"></a>Data | [STD-001 Customer data stays in Australia](../standards/std-001-residency.md)<br>[STD-002 AI data](../standards/std-002-ai-class.md)<br>[STD-005 No real data in testing](../standards/std-005-test-data.md)<br>[STD-006 Data loss prevention](../standards/std-006-data-loss.md)<br>[STD-007 Keeping data](../standards/std-007-data-retention.md) | CISO |
| <a id="ai"></a>AI | [STD-026 Agent ownership and inventory](../standards/std-026-agent-ownership.md)<br>[STD-028 Human oversight](../standards/std-028-human-oversight.md)<br>[STD-029 Approved models, no training](../standards/std-029-approved-models.md)<br>[STD-031 Testing and fairness](../standards/std-031-agent-evaluation.md)<br>[STD-033 Agent identity and tracing](../standards/std-033-agent-traceability.md)<br>[STD-035 Agent kill switch](../standards/std-035-kill-switch.md)<br>[STD-036 Prompt injection and tools](../standards/std-036-prompt-injection.md) | Chief risk officer, and CISO for [STD-036](../standards/std-036-prompt-injection.md) |
| <a id="resilience"></a>Resilience | [STD-040 Incident response](../standards/std-040-incident-response.md)<br>[STD-041 Immutable backups](../standards/std-041-immutable-backups.md)<br>[STD-042 Supplier checks and exit plans](../standards/std-042-supplier-risk.md) | CISO, and the chief risk officer for [STD-042](../standards/std-042-supplier-risk.md) |
| <a id="delivery"></a>Delivery | [STD-022 Change control](../standards/std-022-change-control.md)<br>[STD-024 Software supply chain](../standards/std-024-supply-chain.md)<br>[STD-046 Application register and budget](../standards/std-046-application-register.md)<br>[STD-052 Old systems switched off](../standards/std-052-switch-off.md) | CISO for [STD-022](../standards/std-022-change-control.md) and [STD-024](../standards/std-024-supply-chain.md), and the architecture review board for the other two |

**Not repeated here:** what the principles already cover, such as an owner for every data set ([PRI-005](../principles/pri-005-data-owners.md)), everything as code ([PRI-006](../principles/pri-006-as-code.md)) and a tested recovery tier ([PRI-008](../principles/pri-008-failure.md)).

## Patterns

| Group | Patterns | Owner |
| --- | --- | --- |
| Security | [PAT-003 Customer sign-in](../patterns/pat-003-sign-in.md)<br>[PAT-004 Zero trust access for staff](../patterns/pat-004-zero-trust.md) | CISO |
| Integration | [PAT-001 Share through one approved interface](../patterns/pat-001-interface.md)<br>[PAT-002 Integration inside one company](../patterns/pat-002-integration.md)<br>[PAT-005 API gateway](../patterns/pat-005-api-gateway.md)<br>[PAT-006 Replacing old systems step by step](../patterns/pat-006-step-wise.md) | CISO for [PAT-001](../patterns/pat-001-interface.md), and the architecture review board for the rest |
| Data | [PAT-007 Data platform for reporting](../patterns/pat-007-data-platform.md) | Architecture review board |
| AI | [PAT-008 AI agents using tools, with a person approving](../patterns/pat-008-agent-tools.md)<br>[PAT-009 AI answering from the group’s own documents](../patterns/pat-009-document-answers.md) | Chief risk officer |
| Resilience | [PAT-010 Failing over between two regions](../patterns/pat-010-two-regions.md)<br>[PAT-011 Handling failures safely](../patterns/pat-011-safe-failure.md) | Architecture review board |
| Delivery | [PAT-012 Secure delivery pipeline](../patterns/pat-012-secure-pipeline.md) | CISO |

## Fix times

How fast a known security hole has to be fixed ([STD-049](../standards/std-049-vulnerability-management.md)). The shortest time that fits is the one that counts.

| The hole | Fixed within | What finds it, and how often it looks |
| --- | --- | --- |
| Critical, or being attacked | 48 hours | Alerts from the Australian Cyber Security Centre and suppliers, read every day. Qualys on servers and Wiz on the clouds, every day |
| On anything that faces the internet | Two weeks | The same two, and the yearly penetration test |
| Everything else | A month | The same two. GitHub’s scan covers code and what it’s built from, on every change |

**How it compares:** the Australian Signals Directorate’s [Essentials for enterprise IT](https://www.cyber.gov.au/sites/default/files/2026-10/ASD%20Essentials%20for%20enterprise%20IT.pdf) lets each organisation set its own times by risk, so these fit. Its [December 2026 manual](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management), written for government systems, is faster in places: 24 hours when a system is being attacked, or faces the internet and has a known way in, seven days for the other holes that face the internet, and two weeks for the rest.

## Where the old numbers went

Fifty standards became 30 on 24 December 2026, by joining the ones that belong together. An old number is never used again.

| Old | Now | Old | Now | Old | Now |
| --- | --- | --- | --- | --- | --- |
| 004 | [STD-003.2](../standards/std-003-encrypted-everywhere.md) | 020 | [STD-019.2](../standards/std-019-private.md) | 037 | [STD-036.2](../standards/std-036-prompt-injection.md) |
| 008 | [STD-007.2](../standards/std-007-data-retention.md) | 021 | [STD-009.2](../standards/std-009-company-isolation.md) | 039 | [STD-038.2](../standards/std-038-immutable-logging.md) |
| 011 | [STD-010.2](../standards/std-010-interfaces.md) | 023 | [STD-022.2](../standards/std-022-change-control.md) | 043 | [STD-042.2](../standards/std-042-supplier-risk.md) |
| 012 | [STD-010.3](../standards/std-010-interfaces.md) | 025 | [STD-022.3](../standards/std-022-change-control.md) | 044 | [STD-029.2](../standards/std-029-approved-models.md) |
| 016 | [STD-014.2](../standards/std-014-read-only.md) | 027 | [STD-026.2](../standards/std-026-agent-ownership.md) | 045 | [STD-003.3](../standards/std-003-encrypted-everywhere.md) |
| 017 | [STD-014.3](../standards/std-014-read-only.md) | 030 | [STD-002.2](../standards/std-002-ai-class.md) | 047 | [STD-046.2](../standards/std-046-application-register.md) |
| 050 | [STD-018.2](../standards/std-018-trusted-access.md) | 032 | [STD-031.2](../standards/std-031-agent-evaluation.md) | 048 | Dropped. Each solution sets its own speed ([Requirements 3](requirements.md#3-non-functional)) |
|  |  | 034 | [STD-033.1](../standards/std-033-agent-traceability.md) |  |  |

Two principles went the same way: PRI-002 is now part of [PRI-001](../principles/pri-001-secure.md), and PRI-004 part of [PRI-003](../principles/pri-003-buy-first.md).

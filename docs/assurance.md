# Assurance

How the group shows its controls exist, work and meet the rules in [Compliance 1](../compliance/rules.md#1-rules). Each platform and solution keeps its own evidence. The levels of risk, exceptions and sign-off are in [risk/](../risk/README.md), and deadlines and testing are in [compliance/](../compliance/README.md).

## 1. Owners

Nobody covers a whole framework alone, so each control has one owner:

- **The platform:** the shared controls, such as guardrails, logging and keys. It’s built to the strictest rule any company faces.
- **The solution team:** the controls inside its app.
- **The company and the group:** what no code can cover, which is board accountability, materiality decisions, regulator notices, staff vetting and the risk register.

Building on the platform doesn’t make a company compliant by itself. It gives each risk team evidence to judge.

## 2. Evidence levels

Every doc describes the target. These four levels say how far each control has got, and every platform and solution uses the same words:

1. **Designed:** written in a doc, and not in a repo yet.
2. **In code:** in the repo, with no test of its own.
3. **Tested with mocks:** has a test that runs without a cloud account.
4. **Proven live:** tested in a real cloud.

Every register shows these in a column called Evidence, and each cell starts with a level. If that level covers only part of the row, the cell says which part. None means there’s nothing to show. A Status column is something else: where a thing is in its life, such as draft or in use.

The platform’s controls are tested with mocks, the split between companies included. landing-zones has code for four of the nine [blueprints](../blueprints/README.md): base, web app, data platform and AI agent. The other five are only designed, and so are the API gateway and the event stream. The bank’s account check ([Account check](../designs/account-check.md)) is only designed. Proving them live is the last step, and it needs the platform running in a real cloud.

## 4. Design reviews

The architecture review board (ARB) meets every two weeks. It looks at each project twice: at design, and again before it goes live.

| Who | Part |
| --- | --- |
| Enterprise architect | Chairs it, and signs |
| Enterprise security architect, cloud security architect | Members. One of the two has to be there |
| Head of cloud | Member, and has to be there |
| Data architect, integration architect | Members |
| Someone from the design’s company | Member for that design |

- **To book one:** the solution architect raises a review request in ServiceNow for the next meeting. The design pack goes to the members a week ahead. At the meeting the architect presents it and takes questions, and the minutes record the answer and any conditions, each with an owner.
- **To decide anything:** the chair, one security architect and the head of cloud are there. If the head of cloud asked, the integration architect stands in.
- **Not your own:** nobody reviews their own design. If it’s the chair’s, the enterprise security architect chairs.
- **No agreement:** the chief information officer decides. A security member can also take it to the CISO, and a breach of a must rule still needs an [exception](../risk/exceptions.md#5-exceptions).

It asks five questions, the last one only at the second review:

1. Does it pass the check for each principle, or have an exception that’s in date ([Vision 1.1](vision.md#11-checks))?
2. Does it meet the 11 requirements, and at what evidence level?
3. Does it meet the standards, with the group’s tools and approved models ([Standards](standards.md), [Technology 1](technology.md#1-tools) and [2](technology.md#2-ai-models))?
4. If it has an AI agent, does it meet the AI policy ([POL-002](../policies/pol-002-responsible-ai.md))?
5. Does the build follow every accepted decision, and none that’s been replaced ([The five lines](../decisions/README.md#the-five-lines))?

The second review starts from the [go-live checklist](../templates/go-live.md). Each review ends in go, go with conditions, or not yet. The answers go in the project’s own Assurance tab.

arch-desk can do the checking. Its agents draft the answers, and the board’s chair signs in the app as the named reviewer. That signed record stays in arch-desk, and the project’s Assurance tab links to it.

Every condition has an owner and a date, and is one of two kinds:

- **Must-fix:** it closes only when anyone can open the proof, such as a dated test result. “In progress” leaves it open, and nothing goes live while one is open.
- **Advice:** worth doing, and it doesn’t hold anything up.

So the second review can say go with conditions only when all that’s left is advice.

The board counts the designs changed at the first review, because each one was fixed before the build. The count goes to the chief information officer every quarter.

### 4.1 Example review

*Example only. Neither review has been held, and nothing has been built.*

This is the account check in [Account check](../designs/account-check.md), taken through both reviews. The first five lines are the ones every record starts with ([The five lines](../decisions/README.md#the-five-lines)).

| Question | Review 1, at design | Review 2, before go-live |
| --- | --- | --- |
| Number | REV-01 | REV-02 |
| Owner | The bank’s system owner | The bank’s system owner |
| Status | Draft | Draft |
| Signed by | Nobody yet. The review board’s chair signs it | Nobody yet. The review board’s chair signs it |
| Good until | The design changes | The design changes |
| Principles | Follows nine. [PRI-003](../principles/pri-003-buy-first.md) is open, because the banks’ own name check hasn’t been compared yet | Still follows all ten, and it’s built as drawn |
| Requirements | Meets [REQ-01](requirements.md#req-01) with one narrow, approved interface. Evidence level: designed | All four tests in [Account check](../designs/account-check.md) have dated results |
| Tools and models | Uses the platform’s hub and firewall, with no AI model | Nothing new was added |
| AI policy | Doesn’t apply, because there’s no agent | Still doesn’t apply |
| Decisions | Not asked until review 2 | The bank answers only yes or no, as [DEC-01](../decisions/dec-01-bank-answers.md) says |
| Residual risk, the risk left after the controls | Low: someone guesses account numbers | The system owner has accepted it ([Risk 3.1](../risk/strategy.md#31-sign-off)) |
| Outcome | Example: go, with two must-fix conditions before the build starts. The banks’ own name check is compared and doesn’t fit, and the bank’s system owner sets UnderCover’s daily cap. The proof is both, written into the design | Go if every test passes and both conditions are closed. Otherwise, not yet |

## 6. Health check

Once a month, the enterprise architect goes through the group’s records and lists what’s late. The list goes to the architecture review board, and each owner fixes their own. None has been run yet, and the first is due by 31 January 2027. Monthly and 30 days are the group’s own picks.

| Look for | It’s late when |
| --- | --- |
| Must-fix conditions | One is still open past its date |
| Exceptions | One is past its end date, or ends in the next 30 days |
| Sign-offs | One is past its good until date, or something that brings it back early has happened ([Risk 3.1](../risk/strategy.md#31-sign-off)) |
| Decisions | One is still a draft after 30 days |
| Yearly reviews, such as the standards, and interfaces between companies | One is past its date |
| Requirements and controls | A requirement has no test, or a control has no reason ([Requirements 1](requirements.md#1-coverage)) |
| Tests | One has no result, or is past the date it’s next due ([Compliance 5](../compliance/testing.md#5-testing)) |
| Benefits checks | A system has been live for more than six months, and its sponsor hasn’t done one ([Lifecycle 7](lifecycle.md#7-operate)) |
| Technical debt | The change that clears it is done, and it’s still on the list ([Roadmap 4](roadmap.md#4-technical-debt)) |
| Policies and registers | A policy is past its review date, or a register still has a blank that someone was asked to fill ([Policies](../policies/README.md), and [Risk 4](../risk/risks.md#4-risks) to [8](../risk/ai-systems.md#8-ai-systems)) |

## 10. Foundations

The Australian Signals Directorate (ASD) names ten foundations for a design that can be defended, and doesn’t rank them. The scores are from 22 December 2026, going by what’s in the landing-zones repo. The target is 3 for all ten.

| Score | Means | Evidence level ([section 2](#2-evidence-levels)) |
| --- | --- | --- |
| 0 | Not planned | None |
| 1 | Designed | Designed |
| 2 | Built | In code, or tested with mocks |
| 3 | Built and tested | Proven live |

With no evidence either way, write unknown and not a score. Tested with mocks stays at 2, because it shows that the code is right and not that a cloud obeys it. A foundation with a main part missing, or only designed, can’t score above 1. The GR numbers are the platform’s guardrails, explained in [Requirements](requirements.md).

| Foundation | Score | Evidence today | What gets it to 3 |
| --- | --- | --- | --- |
| 1. Centrally managed enterprise identities | 2 | Entra ID sign-in and groups for all three clouds, tested with mocks | Staff signing in to live clouds, with SailPoint filling the groups |
| 2. High confidence authentication | 2 | Sign-in that resists phishing, and no long-lived keys (GR-09), tested with mocks | A weaker sign-in refused in a live cloud |
| 3. Contextual authorisation | 1 | The data perimeter (GR-12) is tested with mocks. Checking a person’s device is only designed ([Laptops and phones](../designs/devices.md)), and nothing rechecks them during a session | Both designed, built and tested live |
| 4. Reliable asset inventory | 1 | Required tags (GR-07) are tested with mocks. The ServiceNow side is only designed | ServiceNow built, and checked against what’s really running |
| 5. Secure endpoints | 1 | The server agents are tested with mocks. [STD-018.2](../standards/std-018-trusted-access.md) covers staff laptops and phones, and it’s only designed | Laptops and phones built, then both tested live |
| 6. Reduced attack surface | 2 | No direct internet (GR-02) and no public storage (GR-03), tested with mocks | Both refused in a live cloud |
| 7. Resilient networks | 2 | Separate network segments and a second region, tested with mocks | A dated failover test |
| 8. Secure-by-Design | 2 | Each guardrail has an insecure sample it must catch. The workflows are written and switched off | The workflows on, and blocking an insecure change |
| 9. Comprehensive validation and assurance | 2 | Tests for every module and policy, run without a cloud account | Live checks and a recovery test, with dates |
| 10. Continuous and actionable monitoring | 1 | Locked logs (GR-06) are tested with mocks. Alerts from AWS and Microsoft Defender don’t reach Sentinel yet | Every alert in Sentinel, and one followed through to a fix |

Reaching 3 needs the platform running in a real cloud, due by 31 March 2027 ([the 2027 plan](../compliance/plan.md)). There’s no date for all ten yet.

**Credit:** the names and numbers are from ASD’s [Foundations for modern defensible architecture](https://www.cyber.gov.au/business-government/secure-design/secure-by-design/modern-defensible-architecture/foundations-for-modern-defensible-architecture), used under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). The scale and the scores aren’t ASD’s.

## 11. IRAP

The Infosec Registered Assessors Program checks systems that hold Australian Government data, and the group holds none, so it doesn’t apply. In landing-zones, its mapping is for educational purposes.

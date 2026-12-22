<div align="center">

# Reef Architecture

**One group. One set of rules. Every control traced to a reason.**

The enterprise architecture of a made-up Australian financial group: its principles, standards, patterns, systems, decisions and reference designs.

[![Checks](https://img.shields.io/badge/checks-on%20every%20pull%20request-1F6FD6)](.github/workflows/checks.yml)
[![Rules](https://img.shields.io/badge/rules-plain%20markdown-1F6FD6)](#what-each-folder-holds)
[![Group](https://img.shields.io/badge/the%20group-made%20up-57606A)](#who-reef-is)

[Who Reef is](#who-reef-is) · [How it fits together](#how-it-fits-together) · [From risk to control](#from-a-risk-to-a-rule-to-a-control) · [Start here](#start-here) · [Folders](#what-each-folder-holds) · [Standards](#standards) · [Change a rule](#change-a-rule) · [Status](#status)

</div>

<p align="center">
  <img src="docs/images/big-picture.svg" alt="One listed group, three companies, one shared platform" width="100%">
</p>

## Who Reef is

Reef Financial Group owns a bank, a travel insurance business and a health fund. This repo holds what’s true for all three.

**The group is made up.** So are its people, its figures and the systems it runs. The project statuses and evidence levels are real, and say what the repos hold today.

| Company | What it does | Its solution |
| --- | --- | --- |
| Reef Bank | A bank licensed by the Australian Prudential Regulation Authority (APRA), with about 2 million customers | aml-agents, which triages money laundering alerts |
| UnderCover | Sells travel insurance that an outside insurer underwrites, with about 40,000 claims a year | travel-claims, which assesses travel claims |
| Health Assist | A private health fund with hospital and extras cover, and about 300,000 members | health-assist, which answers members and assesses health claims |

A listed holding company owns all three side by side. Trouble in one is easier to keep away from the others that way, and customer deposits stay ring-fenced in the bank.

## How it fits together

There are three layers, and each one sets the rules for the one below.

| Layer | What it holds | Where it is |
| --- | --- | --- |
| Enterprise | What the group needs: its goals, risks, rules and decisions | This repo |
| Platform | What every app runs on: the shared cloud foundation, on AWS, Azure and Google Cloud | [landing-zones](https://github.com/euginevd/landing-zones) |
| Solution | What each app does | [aml-agents](https://github.com/euginevd/aml-agents), [travel-claims](https://github.com/euginevd/travel-claims) and health-assist, which is private |

- **Shared:** the group shares its technology and its rules.
- **Kept apart:** each company keeps its own customers, data and risk. The companies treat each other as outsiders.
- **One narrow path:** one company gets data from another only through an approved interface ([PAT-001](patterns/pat-001-share-through-one-approved-interface.md)). Health details, and anything about a suspicious matter report, are never shared ([STD-011](standards/std-011-never-shared.md)).

The [context](docs/context.md) has the full picture, with the group’s goals, top risks, structure and the laws it works under.

## From a risk to a rule to a control

Security starts from what the business needs. Every control traces back to a risk or goal, through a requirement, and ends in proof.

<p align="center">
  <img src="docs/images/security-layers.svg" alt="Every control traces back to a business risk" width="100%">
</p>

The same example, with where each step is kept:

| Step | Here | Kept in |
| --- | --- | --- |
| Risk | Customer data gets mixed between companies | [Context 2](docs/context.md#2-drivers) |
| Need | Separated: one company’s data never reaches another without an approved interface | [Security 3](docs/security.md#3-attributes) |
| Requirement | [REQ-01](docs/requirements.md#req-01), with its control, owner and test | [Requirements](docs/requirements.md) |
| Rules | [STD-009](standards/std-009-companies-kept-apart.md), [STD-010](standards/std-010-approved-interfaces-only.md) and [STD-011](standards/std-011-never-shared.md) | [standards/](standards) |
| Control | Separate accounts, networks and keys for each company | [landing-zones](https://github.com/euginevd/landing-zones) |
| Proof | One company’s role is refused by another’s storage. Tested with mocks, and not in a real cloud yet | [Assurance 2](docs/assurance.md#2-evidence-levels) |

## Start here

Read these in order:

1. [docs/context.md](docs/context.md): the group, its goals, its risks and the laws it works under.
2. [docs/vision.md](docs/vision.md): the eight principles, and the AI policy.
3. The rules: [principles/](principles), [standards/](standards) and [patterns/](patterns).
4. [docs/security.md](docs/security.md): what security has to deliver, and who trusts whom.
5. [docs/roadmap.md](docs/roadmap.md): where the group is now, and what comes next.

Or go straight to what you need:

| You are | Read first |
| --- | --- |
| Designing a solution | [Vision](docs/vision.md), the [standards](#standards), [Technology](docs/technology.md) and the [reference designs](reference) |
| In risk or audit | [Requirements](docs/requirements.md) and [Assurance](docs/assurance.md) |
| In security | [Security](docs/security.md), the [standards](#standards) and [Assurance 7 to 11](docs/assurance.md#7-security-checks) |
| Planning what to build | [Business](docs/business.md), [Application](docs/application.md) and [Roadmap](docs/roadmap.md) |
| A coding agent | [AGENTS.md](AGENTS.md) |

## What each folder holds

| Folder | What’s in it |
| --- | --- |
| [principles/](principles) | Eight rules every design follows, one file each |
| [standards/](standards) | 48 rules every company and project follows, security included, one file each |
| [patterns/](patterns) | Approved ways to do something, one file each. There’s one so far |
| [reference/](reference) | Reference designs to copy from, each with its diagram |
| [systems/](systems) | One file for each system Reef runs |
| [decisions/](decisions/README.md) | Group-wide decisions, numbered, with why |
| [docs/](docs) | Background, roles and governance |
| [scripts/](scripts) | The checks, which anyone can run |

Each rule is one short file. It says who owns the rule, whether it’s a must or a should, why it’s there, one example that passes and one that fails. [STD-001](standards/std-001-customer-data-stays-in-australia.md) is a good first one.

- **Must:** it holds up a design until it’s fixed or has an exception.
- **Should:** it can wait, with a condition and a date.

### Standards

The rules are the group’s own. Sections 1 to 9 are its nine sets of security rules. CISO is short for chief information security officer.

| Section | Standards | Owner |
| --- | --- | --- |
| <a id="standards-1"></a>1. Data and keys | [STD-001 Customer data stays in Australia](standards/std-001-customer-data-stays-in-australia.md)<br>[STD-002 AI data keeps its class](standards/std-002-ai-data-keeps-its-class.md)<br>[STD-003 Encrypted everywhere](standards/std-003-encrypted-everywhere.md)<br>[STD-004 Our own keys](standards/std-004-our-own-keys.md)<br>[STD-005 No real data in testing](standards/std-005-no-real-data-in-testing.md)<br>[STD-006 Labelled and kept in](standards/std-006-labelled-and-kept-in.md)<br>[STD-007 Kept for a set time](standards/std-007-kept-for-a-set-time.md)<br>[STD-008 Short agent memory](standards/std-008-short-agent-memory.md) | CISO |
| <a id="standards-2"></a>2. Separation | [STD-009 Companies kept apart](standards/std-009-companies-kept-apart.md)<br>[STD-010 Approved interfaces only](standards/std-010-approved-interfaces-only.md)<br>[STD-011 Never shared](standards/std-011-never-shared.md)<br>[STD-012 Group functions see less](standards/std-012-group-functions-see-less.md) | CISO |
| <a id="standards-3"></a>3. Identity | [STD-013 One sign-in](standards/std-013-one-sign-in.md)<br>[STD-014 Look, don’t touch](standards/std-014-look-dont-touch.md)<br>[STD-015 No long-lived keys](standards/std-015-no-long-lived-keys.md)<br>[STD-016 Least access](standards/std-016-least-access.md)<br>[STD-017 Emergency access](standards/std-017-emergency-access.md)<br>[STD-018 Trusted access only](standards/std-018-trusted-access-only.md) | CISO |
| <a id="standards-4"></a>4. Network | [STD-019 Private by default](standards/std-019-private-by-default.md)<br>[STD-020 One way in, one way out](standards/std-020-one-way-in-one-way-out.md)<br>[STD-021 Prod kept apart](standards/std-021-prod-kept-apart.md) | CISO |
| <a id="standards-5"></a>5. Delivery | [STD-022 Reviewed changes](standards/std-022-reviewed-changes.md)<br>[STD-023 Checked before merge](standards/std-023-checked-before-merge.md)<br>[STD-024 Trusted parts](standards/std-024-trusted-parts.md)<br>[STD-025 Coding agents never merge](standards/std-025-coding-agents-never-merge.md) | CISO |
| <a id="standards-6"></a>6. AI agents | [STD-026 Owned](standards/std-026-owned.md)<br>[STD-027 Registered](standards/std-027-registered.md)<br>[STD-028 People decide](standards/std-028-people-decide.md)<br>[STD-029 Approved models only](standards/std-029-approved-models-only.md)<br>[STD-030 Least data](standards/std-030-least-data.md)<br>[STD-031 Tested before release](standards/std-031-tested-before-release.md)<br>[STD-032 Fair](standards/std-032-fair.md)<br>[STD-033 Traceable](standards/std-033-traceable.md)<br>[STD-034 Own identity](standards/std-034-own-identity.md)<br>[STD-035 Stoppable](standards/std-035-stoppable.md)<br>[STD-036 Input is data](standards/std-036-input-is-data.md)<br>[STD-037 Few tools](standards/std-037-few-tools.md) | Chief risk officer for [STD-026](standards/std-026-owned.md) to [STD-035](standards/std-035-stoppable.md), and CISO for the last two |
| <a id="standards-7"></a>7. Detection and recovery | [STD-038 Locked logs](standards/std-038-locked-logs.md)<br>[STD-039 Alerts in one place](standards/std-039-alerts-in-one-place.md)<br>[STD-040 Incident steps](standards/std-040-incident-steps.md)<br>[STD-041 Locked backups](standards/std-041-locked-backups.md) | CISO |
| <a id="standards-8"></a>8. Suppliers | [STD-042 Checked before use](standards/std-042-checked-before-use.md)<br>[STD-043 A way out](standards/std-043-a-way-out.md)<br>[STD-044 No training on our content](standards/std-044-no-training-on-our-content.md) | CISO |
| <a id="standards-9"></a>9. Crypto readiness | [STD-045 Post-quantum in time](standards/std-045-post-quantum-in-time.md) | CISO |
| <a id="standards-10"></a>10. Running | [STD-046 On record](standards/std-046-on-record.md)<br>[STD-047 Budget](standards/std-047-budget.md)<br>[STD-048 Speed target](standards/std-048-speed-target.md) | Architecture review board |

- **Separation:** the platform is shared. Customer data stays with the company that holds it, as if the others were outside the group.
- **AI agents:** the first ten are the group’s AI policy ([Vision 2](docs/vision.md#2-ai-policy)). The last two are security rules on top of it.
- **Crypto readiness:** post-quantum cryptography uses algorithms that future quantum computers can’t break. The Australian Signals Directorate (ASD) advises moving off traditional public-key cryptography by the end of 2030.
- **Not repeated here:** what the principles already cover. That’s an owner, a company and a class for every data set ([PRI-005](principles/pri-005-business-owns-its-data.md)), the group’s own tools ([PRI-004](principles/pri-004-reuse-before-new.md)), everything as code ([PRI-006](principles/pri-006-everything-as-code.md)) and a tested recovery tier ([PRI-008](principles/pri-008-design-for-failure.md)).

[Requirements 1](docs/requirements.md#1-coverage) says which rules check each requirement.

## Change a rule

1. **See what depends on it.** [Requirements 2](docs/requirements.md#2-impact-assessment) lists what to look at. A change to something shared needs that list on its issue or pull request.
2. **Edit the file, or add one.** A principle goes in principles/, a standard in standards/ and an approved way to do something in patterns/. A new rule takes the next free number. An ID never changes, and is never used twice. [AGENTS.md](AGENTS.md#rule-files) has the format.
3. **Run the checks.** They need Python and nothing else:

   ```sh
   python3 scripts/check.py
   ```

4. **Open a pull request.** The checks run again. The owner on the file approves it, and a person merges it. The people are made up, so Eugine stands in for all of them (*proposed*).

A design that can’t meet a rule needs an exception, with an owner and an end date within 12 months. [Assurance 9](docs/assurance.md#9-security-exceptions) has how that works.

## Status

- **The rules:** written, and checked on every pull request.
- **The controls behind them:** the platform’s are tested with mocks, and none has run in a real cloud yet. The account check between two companies is only designed. [Assurance 2](docs/assurance.md#2-evidence-levels) explains the levels.

<details>
<summary><b>What’s still proposed</b></summary>

These parts keep that mark until Eugine agrees to them:

- **Rules:** every ID, and the file names. For the principles, the examples. For the standards, the whys, the must or should, the examples, the owners of sections 6 and 10, and [STD-046](standards/std-046-on-record.md) to [STD-048](standards/std-048-speed-target.md) as standards, because they turn group minimums into rules. For [PAT-001](patterns/pat-001-share-through-one-approved-interface.md), the ID, its owner, that it’s a must, and the examples.
- **Systems:** the file format.
- **Decisions:** the numbers, the file names, the owners, how long each is good for, and any reason marked that way in its record.
- **Business and data:** the maturity ratings ([Business 1.1](docs/business.md#11-maturity)) and the data owners ([Data 5](docs/data.md#5-data-owners)).
- **Governance:** the assumption owners ([Context 4.1](docs/context.md#41-assumptions)), the RACI split ([Roles 3](docs/roles.md#3-raci)), the risk levels before and after controls ([Assurance 8.1](docs/assurance.md#81-before-and-after)), and how arch-desk fits into design reviews ([Assurance 4](docs/assurance.md#4-design-reviews)).
- **This repo:** Eugine standing in for every owner, the reading order above, and the folder, file names and format of the diagrams.

</details>

## Using it with arch-desk

You don’t need any other tool to use this repo. arch-desk is a separate tool that reviews designs against an organisation’s rules, with a named architect signing each decision. It can take its rules from here: it reads principles/, standards/ and patterns/, and systems/ for portfolio plans. It only ever reads them, and the signed records stay in arch-desk.

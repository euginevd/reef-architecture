<div align="center">

# Reef Architecture

**One group. One set of rules. Every control traced to a reason.**

The enterprise architecture of a made-up Australian financial group: its principles, standards, patterns, systems, decisions and reference designs.

[![Checks](https://img.shields.io/badge/checks-on%20every%20pull%20request-1F6FD6)](.github/workflows/checks.yml)
[![Rules](https://img.shields.io/badge/rules-plain%20markdown-1F6FD6)](docs/standards.md)
[![Group](https://img.shields.io/badge/the%20group-made%20up-57606A)](#who-reef-is)
[![Licence](https://img.shields.io/badge/licence-MIT-555)](LICENSE)

[Who Reef is](#who-reef-is) · [Who reads what](#who-reads-what) · [Status](#status) · [Standards](docs/standards.md) · [Context](docs/context.md) · [Licence](LICENSE)

</div>

<p align="center">
  <img src="docs/images/layers.svg" alt="Each layer sets the rules for the one below" width="100%">
</p>

Each layer sets the rules for the one below: this repo, then the shared cloud platform in [landing-zones](https://github.com/euginevd/landing-zones), then each company’s solution: [aml-agents](https://github.com/euginevd/aml-agents), [travel-claims](https://github.com/euginevd/travel-claims) and health-assist, which is private.

## Who Reef is

Reef Financial Group owns a bank, a travel insurance business and a health fund, and this repo holds what’s true for all three. **The group is made up,** and so are its people, its figures and the systems it runs. The project statuses and evidence levels are real, and say what the repos hold today.

<details>
<summary><b>The companies</b></summary>

<p align="center">
  <img src="docs/images/big-picture.svg" alt="One listed group, three companies, one shared platform" width="100%">
</p>

| Company | What it does | Its solution |
| --- | --- | --- |
| Reef Bank | A bank licensed by the Australian Prudential Regulation Authority (APRA), with about 2 million customers | aml-agents, which triages money laundering alerts |
| UnderCover | Sells travel insurance that an outside insurer underwrites, with about 40,000 claims a year | travel-claims, which assesses travel claims |
| Health Assist | A private health fund with hospital and extras cover, and about 300,000 members | health-assist, which answers members and assesses health claims |

A listed holding company owns all three side by side. Trouble in one is easier to keep away from the others that way, and customer deposits stay ring-fenced in the bank.

| Layer | What it holds | Where it is |
| --- | --- | --- |
| Enterprise | What the group needs: its goals, risks, rules and decisions | This repo |
| Platform | What every app runs on: the shared cloud foundation, on AWS, Azure and Google Cloud | [landing-zones](https://github.com/euginevd/landing-zones) |
| Solution | What each app does | [aml-agents](https://github.com/euginevd/aml-agents), [travel-claims](https://github.com/euginevd/travel-claims) and health-assist, which is private |

- **Shared:** the group shares its technology and its rules.
- **Kept apart:** each company keeps its own customers, data and risk. The companies treat each other as outsiders.
- **One narrow path:** one company gets data from another only through an approved interface ([PAT-001](patterns/pat-001-share-through-one-approved-interface.md)). Health details, and anything about a suspicious matter report, are never shared ([STD-011](standards/std-011-prohibited-data-sharing.md)).

The [context](docs/context.md) has the full picture, with the group’s goals, top risks, structure and the laws it works under.

</details>

## Who reads what

| You are | Read first |
| --- | --- |
| Designing a solution | [Vision](docs/vision.md), the [standards](docs/standards.md), [Technology](docs/technology.md) and the [reference designs](reference) |
| In risk or audit | [Requirements](docs/requirements.md) and [Assurance](docs/assurance.md) |
| In security | [Security](docs/security.md), the [standards](docs/standards.md) and [Assurance 7 to 11](docs/assurance.md#7-security-checks) |
| Planning what to build | [Business](docs/business.md), [Application](docs/application.md) and [Roadmap](docs/roadmap.md) |
| A coding agent | [AGENTS.md](AGENTS.md) |

## Status

- **The rules:** written, and checked on every pull request.
- **The controls behind them:** the platform’s are tested with mocks, and none has run in a real cloud yet. The account check between two companies is only designed. [Assurance 2](docs/assurance.md#2-evidence-levels) explains the levels.
- **Still proposed:** some parts keep that mark until Eugine agrees to them. [What’s still proposed](docs/proposed.md) lists them.

<details>
<summary><b>From a risk to a rule to a control</b></summary>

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
| Rules | [STD-009](standards/std-009-company-isolation.md), [STD-010](standards/std-010-approved-interfaces-only.md) and [STD-011](standards/std-011-prohibited-data-sharing.md) | [standards/](standards) |
| Control | Separate accounts, networks and keys for each company | [landing-zones](https://github.com/euginevd/landing-zones) |
| Proof | One company’s role is refused by another’s storage. Tested with mocks, and not in a real cloud yet | [Assurance 2](docs/assurance.md#2-evidence-levels) |

</details>

<details>
<summary><b>What each folder holds</b></summary>

| Folder | What’s in it |
| --- | --- |
| [principles/](principles) | Eight rules every design follows, one file each |
| [standards/](standards) | 49 rules every company and project follows, security included, one file each. [docs/standards.md](docs/standards.md) lists them by section |
| [patterns/](patterns) | Approved ways to do something, one file each. There’s one so far |
| [reference/](reference) | Reference designs to copy from, each with its diagram |
| [systems/](systems) | One file for each system Reef runs |
| [decisions/](decisions/README.md) | Group-wide decisions, numbered, with why |
| [docs/](docs) | Background, roles and governance |
| [scripts/](scripts) | The checks, which anyone can run |

Each rule is one short file. It says who owns the rule, whether it’s a must or a should, why it’s there, one example that passes and one that fails. [STD-001](standards/std-001-customer-data-stays-in-australia.md) is a good first one.

- **Must:** it holds up a design until it’s fixed or has an exception.
- **Should:** it can wait, with a condition and a date.

You don’t need any other tool to use this repo. arch-desk is a separate tool that reviews designs against an organisation’s rules, with a named architect signing each decision. It can take its rules from here: it reads principles/, standards/ and patterns/, and systems/ for portfolio plans. It only ever reads them, and the signed records stay in arch-desk.

</details>

<details>
<summary><b>Change a rule</b></summary>

1. **See what depends on it.** [Requirements 2](docs/requirements.md#2-impact-assessment) lists what to look at. A change to something shared needs that list on its issue or pull request.
2. **Edit the file, or add one.** A principle goes in principles/, a standard in standards/ and an approved way to do something in patterns/. A new rule takes the next free number. An ID never changes, and is never used twice. [AGENTS.md](AGENTS.md#rule-files) has the format.
3. **Run the checks.** They need Python and nothing else:

   ```sh
   python3 scripts/check.py
   ```

4. **Open a pull request.** The checks run again. The owner on the file approves it, and a person merges it. The people are made up, so Eugine stands in for all of them (*proposed*).

A design that can’t meet a rule needs an exception, with an owner and an end date within 12 months. [Assurance 9](docs/assurance.md#9-security-exceptions) has how that works.

</details>

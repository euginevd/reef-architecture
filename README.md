<div align="center">

# Reef Architecture

**The enterprise architecture and GRC library of a fictional Australian financial group.**

[![Checks](https://github.com/euginevd/reef-architecture/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/euginevd/reef-architecture/actions/workflows/checks.yml)

[See it work](#see-it-work) · [Who reads what](#who-reads-what) · [What’s inside](#whats-inside) · [What’s real](#whats-real) · [Change a rule](#change-a-rule)

</div>

Reef Financial Group owns a bank, a travel insurance business and a health fund. This repo holds the policies, risks, security architecture and standards all three work under. Governance, risk and compliance (GRC) usually sits in a separate tool. Here it sits beside the architecture, so you can follow a rule from the law behind it to the control that enforces it.

<p align="center">
  <img src="docs/images/big-picture.svg" alt="One listed group, three companies, one shared platform" width="100%">
</p>

This repo sets the rules, the shared platform builds them in, and each company’s solution runs on top.

The code is in [landing-zones](https://github.com/euginevd/landing-zones), [aml-agents](https://github.com/euginevd/aml-agents) and [travel-claims](https://github.com/euginevd/travel-claims). health-assist is private. [Context](docs/context.md) has the group’s goals, structure and constraints.

## See it work

**[One rule, followed to its proof](docs/example.md)** takes “customer data stays in Australia” from the Privacy Act to the test that refuses a storage bucket in the United States. Each step links to the real document or code.

Every control starts from a risk or goal the business has, and ends in proof:

<p align="center">
  <img src="docs/images/security-layers.svg" alt="Every control traces back to a business risk" width="100%">
</p>

## Who reads what

| You are | Read first |
| --- | --- |
| Designing a solution | [Vision](docs/vision.md), the [standards](docs/standards.md), [Technology](docs/technology.md) and the [blueprints](blueprints/README.md) |
| In security | [POL-001](policies/pol-001-information-security.md), then [Security](docs/security.md) and how controls are [tested](compliance/testing.md#5-testing) |
| In risk or audit | The [policies](policies/README.md), [risks](risk/risks.md) and [obligations](compliance/obligations.md), then [Assurance](docs/assurance.md) |
| Dealing with something that’s gone wrong | [Incidents](risk/incidents.md), then the [deadlines](compliance/deadlines.md) for telling regulators |
| On the board | [Appetite](risk/appetite.md), the [top risks](risk/risks.md), the [board report](risk/board-report.md) and the [2027 plan](compliance/plan.md) |
| Building an app | The [base](blueprints/base.md) blueprint, the [patterns](docs/standards.md#patterns) and the [platforms](platforms/README.md) |
| Starting a project | [Portfolio 2](docs/portfolio.md#2-adding-one), then the [forms](templates/README.md) |
| Holding an idea, or something to buy | [Approvals](docs/approvals.md), then the [third-party lifecycle](docs/suppliers.md) if it’s a purchase |
| Planning what to build | [Business](docs/business.md), [Application](docs/application.md) and [Roadmap](docs/roadmap.md) |
| A coding agent | [AGENTS.md](AGENTS.md) |

<sub>The method behind it: [Enterprise security architecture handbook](https://arcvault.com.au/resources/enterprise-security-architecture/)</sub>

## What’s inside

<p align="center">
  <img src="docs/images/library.svg" alt="Every policy is made real by a standard, a design and proof" width="100%">
</p>

Read it from the top down. Each part is there because of the ones above it.

| Part | What it holds |
| --- | --- |
| 1. [Risk](risk/README.md) | What could go wrong, how much is all right, and who owns it |
| 2. [Compliance](compliance/README.md) | The laws, and who shows each one is met |
| 3. [Policies](policies/README.md) | What the group commits to |
| 4. [Principles](docs/vision.md#1-principles) | What the group believes, in ten |
| 5. [Standards](docs/standards.md) | The 32 rules a design has to meet |
| 6. [Patterns](docs/standards.md#patterns) | Twelve set ways to solve one problem |
| 7. [Blueprints](blueprints/README.md) | Nine whole designs to copy |
| 8. [Decisions](decisions/README.md) | What the group chose, and why |
| 9. [Designs](designs/README.md) | How each system or service is put together |

**Supporting folders:** the shared [platforms](platforms/README.md), the list of [systems](systems/README.md), eleven [templates](templates/README.md) for projects, and the [docs](docs/README.md) that hold the architecture and how it’s run.

Each rule is one short file with an owner, a reason, an example that passes and one that fails. [STD-001](standards/std-001-residency.md) is a good first one. A **must** holds up a design until it’s fixed or has an [exception](risk/exceptions.md#5-exceptions). A **should** can wait, with a condition and a date.

## What’s real

- **Real:** The laws, the code in the linked repos, and the evidence levels.
- **Fictional:** The group, its people, its figures and the systems it runs.
- **Tested with mocks:** The platform’s controls. None has run in a live cloud yet ([evidence levels](docs/assurance.md#2-evidence-levels)).
- **Only designed:** The account check between two companies, five of the nine blueprints, the API gateway and what’s in [designs/](designs/README.md). The systems those pages cover can still be in use, and [each one’s file](systems/README.md) says so.
- **Not approved:** Twelve of the thirteen policies are drafts, and no board has approved anything. [What’s still proposed](docs/proposed.md) lists the rest.

A blank in a register means nobody has settled it yet.

A real group would keep a library like this private, because it lists what isn’t protected yet.

## Change a rule

1. **See what depends on it,** using the [impact list](docs/requirements.md#2-impact-assessment).
2. **Edit the file, or add one** in the [rule format](AGENTS.md#rule-files). An ID never changes, and is never used twice.
3. **Run the checks.** They need Python and nothing else:

   ```sh
   python3 scripts/check.py
   ```

4. **Open a pull request.** The checks run again, and the rule’s owner approves it. The enterprise architect stands in for every owner, but can’t sign an exception they own or accept a company’s risk. A coding agent can merge its own once the checks pass, which breaks a rule on purpose. The [exception](risk/exceptions.md#gex-01) for it is a draft. Eugine agreed to it until 23 December 2027 ([DEC-37](decisions/dec-37-agents-merge.md)), and the CISO hasn’t signed it.

[MIT licence](LICENSE)

<div align="center">

# Reef Architecture

**Enterprise Security Architecture · Information Security · Governance, Risk and Compliance**

[![Checks](https://github.com/euginevd/reef-architecture/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/euginevd/reef-architecture/actions/workflows/checks.yml)

</div>

A living, end-to-end enterprise security architecture reference, built around a fictional Australian financial group. Rules trace back to the risk or legal duty behind them, and forward to their evidence, or the gap where there’s none yet.

- **For enterprise security architects:** principles, standards, patterns and blueprints, each traced to a business risk. Start with [Security](docs/security.md), then the [standards](docs/standards.md) and [blueprints](blueprints/README.md).
- **For GRC leads:** risks and legal duties, each with an owner, a control, its proof and its gaps. Start with the [top risks](risk/risks.md), then the [obligations](compliance/obligations.md) and the [2027 plan](compliance/plan.md).

## Architecture library

<p align="center">
  <img src="docs/images/repo-map.svg" alt="Every folder answers one question" width="100%">
</p>

A rule is one short file, with an owner, a reason, an example that passes and one that fails. A **must** holds up a design until it’s fixed or has an [exception](risk/exceptions.md#5-exceptions). A **should** can wait, with a condition and a date.

<details>
<summary><b>Open a part of the library</b></summary>

| Why | Rules | Designs | Running it |
| --- | --- | --- | --- |
| [Compliance](compliance/README.md) | [Policies](policies/README.md) | [Blueprints](blueprints/README.md) | [Platforms](platforms/README.md) |
| [Risk](risk/README.md) | [Principles](docs/vision.md#1-principles) | [Designs](designs/README.md) | [Systems](systems/README.md) |
| [Incidents](risk/incidents.md) | [Standards](docs/standards.md) | [Decisions](decisions/README.md) | [Third parties](docs/suppliers.md) |
| [Board report](risk/board-report.md) | [Patterns](docs/standards.md#patterns) | [All architecture docs](docs/README.md) | [Assurance](docs/assurance.md) |

</details>

<details>
<summary><b>Templates to reuse, with worked examples</b></summary>

| Template | Worked example |
| --- | --- |
| [Solution design](templates/solution-design.md) | [Account check](designs/account-check.md) between two companies |
| [Go-live checklist](templates/go-live.md) | [Both reviews of the account check](docs/assurance.md#41-example-review) |
| [Threat model](templates/threat-model.md) | [travel-claims](https://github.com/euginevd/travel-claims/blob/main/docs/threat-model.md) |
| [Decision record](templates/decision-record.md) | [Customer sign-in](decisions/dec-34-customer-signin.md) |
| [Risk and exception](templates/exception-request.md) | [Bought services and data residency](risk/exceptions/gex-07.md), a draft |
| [Business requirements](templates/requirements.md) | [Three desk comparisons](docs/suppliers.md#worked-example), covering the first steps |

The examples are fictional, and some use their own layout. [All templates](templates/README.md) also covers AI impact, privacy, supplier risk, business impact and continuity.

</details>

## Security architecture lifecycle

<p align="center">
  <img src="docs/images/lifecycle.svg" alt="Security architecture connects strategy to operations, and what’s learned feeds back" width="100%">
</p>

## Architecture in practice

This is the trace for one control, data residency:

| Layer | Data residency |
| --- | --- |
| Law | The Privacy Act says to [protect personal information](compliance/obligations.md#obl-11) |
| Risk | Customer data could be [stolen, leaked or mixed](risk/risks.md#risk-01) |
| Policy | Reef chooses to [keep Restricted data in Australia](policies/pol-001-information-security.md). The Act has no blanket rule that says so |
| Standard | [Sydney and Melbourne only](standards/std-001-residency.md) |
| Control | The platform’s [guardrails](https://github.com/euginevd/landing-zones/blob/main/docs/standards/guardrails.md) refuse other regions |
| Test | A storage bucket in the United States is [refused](https://github.com/euginevd/landing-zones/blob/main/tests/policies/insecure/aws/GR-01.json), tested with mocks |

[The full trace](docs/example.md) has every step, and what isn’t proven yet. [Obligations](compliance/obligations.md) and [requirements](docs/requirements.md) do the same for the rest.

## Enterprise context

Reef Financial Group owns a bank, a travel insurance business and a health fund, all on one cloud platform. Each has its own obligations and its own customers’ data, so none may see another’s without approval. [Context](docs/context.md) has the group’s goals, structure and constraints.

<p align="center">
  <img src="docs/images/big-picture.svg" alt="One listed group, three companies, one shared platform" width="100%">
</p>

## Reference implementations

The rules become code in linked repos. None of it has been deployed to a live cloud.

| Repository | What it does | Status |
| --- | --- | --- |
| [landing-zones](https://github.com/euginevd/landing-zones) | The shared platform on AWS, Azure and Google Cloud | Tested with mocks |
| [aml-agents](https://github.com/euginevd/aml-agents) | Triages money laundering alerts, and an analyst decides | Runs locally. AWS tested with mocks |
| [travel-claims](https://github.com/euginevd/travel-claims) | Assesses travel claims, and code pays small ones | Runs locally. AWS is code only |
| health-assist (private) | Answers members and assesses health claims | Runs locally, with no business case yet |

## Implementation and evidence status

**The laws and the code are real. The group, its people and its figures are fictional.** No board has approved anything, and every policy but [POL-001](policies/pol-001-information-security.md) is a draft.

<details>
<summary><b>What’s only designed or proposed</b></summary>

- **Designed, not built:** the account check, the API gateway, everything in [designs](designs/README.md), and the blueprints with no code yet. Some of those pages cover systems [already in use](systems/README.md).
- **POL-001:** in use, with no approval date recorded.
- **Proposed:** [what nobody has agreed to yet](docs/proposed.md). A blank in a register means nobody has settled it.
- **How far each control has got:** the [four evidence levels](docs/assurance.md#2-evidence-levels).

A real group would keep a library like this private, because it lists what isn’t protected yet.

</details>

## Architecture governance and change control

Every change is a pull request. The checks run, and the rule’s owner approves it. One known exception: coding agents can merge their own changes here, which breaks a group standard. The owner agreed to it, and the CISO hasn’t signed it ([DEC-37](decisions/dec-37-agents-merge.md), [GEX-01](risk/exceptions.md#gex-01)).

<details>
<summary><b>How to change a rule</b></summary>

1. **Assess the impact** with the [impact list](docs/requirements.md#2-impact-assessment).
2. **Edit or add the file** in the [rule format](AGENTS.md#rule-files). An ID never changes, and is never used twice.
3. **Run the checks.** They need Python and nothing else:

   ```sh
   python3 scripts/check.py
   ```

4. **Open a pull request.** The enterprise architect stands in for every owner, but can’t sign an exception they own or accept a company’s risk.

Coding agents read [AGENTS.md](AGENTS.md) first.

</details>

<sub>The method behind it: [Enterprise security architecture handbook](https://arcvault.com.au/resources/enterprise-security-architecture/) · [MIT licence](LICENSE)</sub>

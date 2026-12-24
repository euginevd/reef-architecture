<div align="center">

<img src="docs/images/reef-logo.svg" alt="Reef Financial Group logo" width="72">

# Enterprise Security Architecture

**Reef Financial Group**

A living reference for information security and GRC, built around a fictional Australian financial group.

[![Checks](https://github.com/euginevd/reef-architecture/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/euginevd/reef-architecture/actions/workflows/checks.yml)
[![Mapped to CPS 234, CPS 230 and the Privacy Act](https://img.shields.io/badge/mapped%20to-CPS%20234%2C%20CPS%20230%2C%20Privacy%20Act-1F6FD6)](compliance/rules.md)
[![Evidence: none live yet](https://img.shields.io/badge/evidence-none%20live%20yet-57606A)](#implementation-and-evidence-status)

[Context](#enterprise-context) · [Lifecycle](#security-architecture-lifecycle) · [In practice](#architecture-in-practice) · [Library](#architecture-library) · [Implementations](#reference-implementations) · [Evidence](#implementation-and-evidence-status)

</div>

## Enterprise context

Reef Financial Group is a listed company that owns a bank, a travel insurance business and a health fund, all on one cloud platform. Each has its own obligations and its own customers’ data, so none may see another’s without approval.

This is the group’s enterprise architecture and GRC repository. It sets the security rules all three companies follow.

<p align="center">
  <img src="docs/images/big-picture.svg" alt="One listed group, three companies, one shared platform" width="100%">
</p>

What the group wants, and what limits it, decide what its security has to do:

| Driver | For Reef |
| --- | --- |
| [Goals](docs/context.md#2-drivers) | Easier to deal with, growth, lower cost to serve, customers’ trust and a clean record with regulators |
| [Obligations](compliance/rules.md) | APRA’s rules on information security (CPS 234) and operational risk (CPS 230), the Privacy Act, anti-money laundering law and more |
| [Top risks](risk/posture.md) | Customer data, service outages, third parties, AI and other models, missed obligations, financial crime and cyber attack |
| [Risk appetite](risk/appetite.md) | Very low for customer data reaching another company, financial crime, unfair treatment of customers and missed legal duties |

## Security architecture lifecycle

Security architecture starts with strategy and carries through to operations, and what’s learned there feeds back.

<p align="center">
  <img src="docs/images/lifecycle.svg" alt="Security architecture connects strategy to operations, and what’s learned feeds back" width="100%">
</p>

## Architecture in practice

Every rule traces back to the risk or legal duty behind it, and forward to its evidence, or the gap where there’s none yet. Here’s data residency, from the law to its test:

<p align="center">
  <img src="docs/images/example.svg" alt="A duty to protect data ends up as a refused change" width="100%">
</p>

<details>
<summary><b>Each step, with its source</b></summary>

| Layer | Data residency |
| --- | --- |
| Law | The Privacy Act says to [protect personal information](compliance/obligations.md#obl-11) |
| Risk | Customer data could be [stolen, leaked or mixed](risk/risks.md#risk-01) |
| Policy | Reef chooses to [keep Restricted data in Australia](policies/pol-001-information-security.md). The Act has no blanket rule that says so |
| Standard | [Sydney and Melbourne only](standards/std-001-residency.md) |
| Control | The platform’s [guardrails](https://github.com/euginevd/landing-zones/blob/main/docs/standards/guardrails.md) refuse other regions |
| Test | A storage bucket in the United States is [refused](https://github.com/euginevd/landing-zones/blob/main/tests/policies/insecure/aws/GR-01.json), tested with mocks |

</details>

[The full trace](docs/example.md) has every step, and what isn’t proven yet.

## Architecture library

Architects will find principles, standards, patterns and blueprints here. GRC leads will find risks and legal duties, each with an owner, a control, its evidence and its gaps.

<p align="center">
  <img src="docs/images/repo-map.svg" alt="Every folder answers one question" width="100%">
</p>

A rule is one short file, with an owner, a reason, an example that passes and one that fails. A **must** holds up a design until it’s fixed or has an [exception](risk/exceptions.md#5-exceptions). A **should** can wait, with a condition and a date.

<details>
<summary><b>What’s in each part</b></summary>

| Part | What it holds |
| --- | --- |
| [Risk](risk/README.md) | The risk register, appetite, exceptions, suppliers and incidents. [Risk on a page](risk/posture.md) has the ones that are Too high, with their gaps and dates |
| [Compliance](compliance/README.md) | Each law and legal duty, who owns it, what covers it, and [the plan](compliance/plan.md) for the gaps |
| [Policies](policies/README.md) | What the group commits to |
| [Principles](docs/vision.md#1-principles), [standards](docs/standards.md) and [patterns](docs/standards.md#patterns) | What a design has to meet, and the approved ways to do it |
| [Blueprints](blueprints/README.md), [designs](designs/README.md) and [decisions](decisions/README.md) | Whole designs to copy, the group’s own designs, and why each choice was made |
| [Platforms](platforms/README.md), [systems](systems/README.md) and [third parties](docs/suppliers.md) | What the group runs, and who it relies on |
| [Architecture docs](docs/README.md) | The business, data, application, technology and [security](docs/security.md) views, and [how controls are assured](docs/assurance.md) |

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

## Reference implementations

The rules become code in linked repos. None of it is running in a live cloud today.

| Repository | What it does | Status |
| --- | --- | --- |
| [landing-zones](https://github.com/euginevd/landing-zones) | The shared platform on AWS, Azure and Google Cloud | Tested with mocks |
| [aml-agents](https://github.com/euginevd/aml-agents) | Triages money laundering alerts, and an analyst decides | Runs locally. AWS tested with mocks |
| [travel-claims](https://github.com/euginevd/travel-claims) | Assesses travel claims, and code pays small ones | Runs locally. AWS is code only |
| health-assist (private) | Answers members and assesses health claims | Work in progress |

## Implementation and evidence status

**The laws and the code are real. The group, its people and its figures are fictional.**

| State | What |
| --- | --- |
| Tested with mocks | The platform’s guardrails, in landing-zones |
| Designed, not built | The account check, the API gateway and the blueprints with no code yet |
| Not proven live | Every control. No evidence here comes from a live cloud |
| Not approved | No board has approved anything, and every policy but POL-001 is a draft |

<details>
<summary><b>How to read these, and what’s still proposed</b></summary>

- **Evidence levels:** every control is designed, in code, tested with mocks or proven live. [Assurance](docs/assurance.md#2-evidence-levels) says what each one means.
- **Designs:** everything in [designs](designs/README.md) is a design only. Some of those pages cover systems [already in use](systems/README.md).
- **POL-001:** in use, with no approval date recorded.
- **Proposed:** [what nobody has agreed to yet](docs/proposed.md). A blank in a register means nobody has settled it.

A real group would keep a library like this private, because it lists what isn’t protected yet.

</details>

<sub>The method behind it: [Enterprise security architecture handbook](https://arcvault.com.au/resources/enterprise-security-architecture/) · [Changing something here](AGENTS.md)</sub>

<div align="center">

# Reef Architecture

**Enterprise Security Architecture · Information Security · Governance, Risk and Compliance**

[![Checks](https://github.com/euginevd/reef-architecture/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/euginevd/reef-architecture/actions/workflows/checks.yml)

[Lifecycle](#security-architecture-lifecycle) · [In practice](#architecture-in-practice) · [Templates](#templates-and-worked-examples) · [Library](#architecture-library) · [Implementations](#reference-implementations) · [Status](#implementation-and-evidence-status) · [Change control](#architecture-governance-and-change-control)

</div>

A living, end-to-end enterprise security architecture reference, built around a fictional Australian financial services group.

It shows how security architecture, information security and governance, risk and compliance (GRC) work together in practice. Business strategy, regulatory obligations and enterprise risk are connected to security design, engineering, operations and assurance.

Alongside the policies, standards and reference architectures are [templates to reuse, with worked examples](#templates-and-worked-examples).

## Enterprise context

Reef Financial Group is a listed company that owns a bank, a travel insurance business and a health fund. Each has its own obligations and its own customers’ data, and all three share one cloud platform. [Context](docs/context.md) covers the group’s goals, structure and constraints.

<p align="center">
  <img src="docs/images/big-picture.svg" alt="One listed group, three companies, one shared platform" width="100%">
</p>

## Security architecture lifecycle

<p align="center">
  <img src="docs/images/lifecycle.svg" alt="Security architecture connects strategy to operations, and what’s learned feeds back" width="100%">
</p>

The library covers all six stages, but operations and assurance are mostly still plans.

## Architecture in practice

**[One rule, followed to its proof](docs/example.md)** traces Reef’s data residency control from obligation and risk, through policy, standard and requirement, to the test that refuses a storage bucket in the United States. Each step links to the document or code.

Keeping the data in Australia is Reef’s own decision, not a blanket rule in the Privacy Act.

The same approach, layer by layer, for keeping the companies’ data apart:

<p align="center">
  <img src="docs/images/security-layers.svg" alt="Every control traces back to a business risk" width="100%">
</p>

## Templates and worked examples

Each template is one page. The examples are fictional, and some use their own layout.

| Task | Template | Worked example |
| --- | --- | --- |
| Solution design | [Solution design](templates/solution-design.md) | [Account check](designs/account-check.md) between two companies |
| Design review and go-live | [Go-live checklist](templates/go-live.md) | [Both reviews of the account check](docs/assurance.md#41-example-review) |
| Threat model | [Threat model](templates/threat-model.md) | [travel-claims](https://github.com/euginevd/travel-claims/blob/main/docs/threat-model.md) |
| Architecture decision | [Decision record](templates/decision-record.md) | [Customer sign-in](decisions/dec-34-customer-signin.md) |
| Risk or exception | [Risk and exception](templates/exception-request.md) | [Bought services and data residency](risk/exceptions/gex-07.md), a draft |
| Buying or building | [Business requirements](templates/requirements.md) | [Three desk comparisons](docs/suppliers.md#worked-example), covering the first steps |

[All templates](templates/README.md) also covers AI impact, privacy, supplier risk, business impact and continuity.

## Architecture library

<p align="center">
  <img src="docs/images/library.svg" alt="Every policy is made real by a standard, a design and proof" width="100%">
</p>

| Part | What it holds |
| --- | --- |
| [Risk](risk/README.md) | Strategy, appetite, the risk registers, incidents and exceptions |
| [Compliance](compliance/README.md) | Laws, obligations, the controls that answer them, and testing |
| [Policies](policies/README.md) | What the group commits to |
| [Principles](docs/vision.md#1-principles) | The beliefs that guide every design |
| [Standards](docs/standards.md) | Rules a design passes or fails |
| [Patterns](docs/standards.md#patterns) | Approved solutions to recurring problems |
| [Blueprints](blueprints/README.md) | Reference architectures for whole systems |
| [Decisions](decisions/README.md) | What the group chose, and why |
| [Designs](designs/README.md) | How each system or service is put together |
| [Platforms](platforms/README.md) and [systems](systems/README.md) | The shared services, and the register of systems |
| [Architecture docs](docs/README.md) | Business, data, application, technology and security architecture |

Each rule is one short file with an owner, a reason, an example that passes and one that fails, such as [STD-001](standards/std-001-residency.md). A **must** holds up a design until it’s fixed or has an [exception](risk/exceptions.md#5-exceptions). A **should** can wait, with a condition and a date.

<sub>The method behind it: [Enterprise security architecture handbook](https://arcvault.com.au/resources/enterprise-security-architecture/)</sub>

## Reference implementations

This repo sets the rules, the shared platform builds them in, and each company’s solution runs on top.

None of these has been deployed to a live cloud.

| Repository | What it implements | Status |
| --- | --- | --- |
| [landing-zones](https://github.com/euginevd/landing-zones) | The shared cloud platform on AWS, Azure and Google Cloud, with guardrails as code | In code and tested with mocks |
| [aml-agents](https://github.com/euginevd/aml-agents) | Reef Bank’s agents for triaging money laundering alerts, with an analyst deciding each one | Runs locally on simulated bank systems. AWS is tested with mocks |
| [travel-claims](https://github.com/euginevd/travel-claims) | UnderCover’s agents for assessing travel claims, with code paying small ones | Runs and is tested locally. AWS is code only |
| health-assist (private) | Health Assist’s agents for members and health claims | Runs locally, with no business case yet |

## Implementation and evidence status

The repos above say how far each one is built and tested, using the [four evidence levels](docs/assurance.md#2-evidence-levels). For this library:

| Status | What it covers |
| --- | --- |
| **Real** | The laws, and the code in the linked repos |
| **Fictional** | The group, its people, its figures and the systems it runs |
| **Designed only** | The account check, the API gateway, everything in [designs](designs/README.md), and the blueprints with no code yet. Some of those pages cover systems [already in use](systems/README.md) |
| **Not approved** | Every policy except [POL-001](policies/pol-001-information-security.md) is a draft. POL-001 is in use with no approval date recorded, and no board has approved anything. [Proposed](docs/proposed.md) lists the rest |

A blank in a register means nobody has settled it yet. A real group would keep a library like this private, because it lists what isn’t protected yet.

## Architecture governance and change control

1. **Assess the impact** with the [impact list](docs/requirements.md#2-impact-assessment).
2. **Edit or add the file** in the [rule format](AGENTS.md#rule-files). Coding agents read [AGENTS.md](AGENTS.md) first. An ID never changes, and is never used twice.
3. **Run the checks.** They need Python and nothing else:

   ```sh
   python3 scripts/check.py
   ```

4. **Open a pull request.** The checks run again, and the rule’s owner approves it. The enterprise architect stands in for every owner, but can’t sign an exception they own or accept a company’s risk.

**Known exception:** coding agents can merge their own changes here, which breaks a group standard. The owner agreed to it, and the CISO hasn’t signed it ([DEC-37](decisions/dec-37-agents-merge.md), [GEX-01](risk/exceptions.md#gex-01)).

[MIT licence](LICENSE)

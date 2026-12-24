# Roadmap

Where the group is now, where it’s heading, and the order of the work in between. The platform comes first, because every solution runs on it.

## 1. Current and target

The gap analysis: where the group is today, where it’s heading, and what closes each gap.

| Area | Current state | Target state | What closes the gap |
| --- | --- | --- | --- |
| Business | Agents designed for financial crime and travel claims, with none live. Health is a blueprint with no business case yet | Each runs in its company, with people deciding anything material | aml-agents, travel-claims |
| Data | Four classes defined. The split between companies is in code and tested with mocks. Reports run on an old warehouse | The split is proven live for every company, and reports run on the data platform | The platform going live, then the warehouse’s move |
| Application | Each solution has its own repo, and most of the main systems are in the data centres | Solutions run on the platform, systems share through APIs and events, and core banking is new | The API gateway, then core banking product by product |
| Technology | The platform is code only in all three clouds. Every change is checked and scanned, and nothing is deployed | Deployed by its own pipeline, with all 14 guardrails blocking wherever the cloud allows it | Switching on |

The enterprise architect owns the target state and the roadmap, and checks both every quarter.

## 2. Steps

<sub>Now runs to mid 2027, next to mid 2028 and later to mid 2031. The dates are rough.</sub>

| Now | Next | Later |
| --- | --- | --- |
| **First AI agents go live,** with a person approving ([DEC-29](../decisions/dec-29-first-agents.md)) | **The API gateway goes in** ([DEC-26](../decisions/dec-26-api-gateway.md)) | **Quantum-safe encryption reaches internal systems,** by the end of 2028 |
| **Reef Bank is ready for the scams rules,** which start on 1 July 2027 ([Scams](../designs/scams.md)) | **Quantum-safe encryption starts at the public edge,** by the end of 2027 | **Core banking is replaced step by step,** with the old one off by June 2031 ([DEC-27](../decisions/dec-27-core-banking.md)) |
| **UnderCover joins the platform:** its exit plan, then the last fixes before travel-claims runs there (TC-05, TC-22 to TC-25) | **The data warehouse moves to the new data platform,** before its support ends on 30 June 2028 ([DEC-28](../decisions/dec-28-data-warehouse.md)) |  |
| **Switching on:** the deploy workflows, then Wiz and Illumio, then the last four guardrails (LZ-23 to LZ-25) | **Health Assist joins the platform:** its request and accounts, once health-assist has a business case (LZ-21, HA-02) |  |

The numbers in brackets are entries in a Changes tab: LZ in landing-zones, TC in travel-claims and HA in health-assist.

### 2.1 Transition architectures

Each stage works by itself, so the group can stop there safely.

| Stage | What the group looks like | It’s reached when |
| --- | --- | --- |
| Today | Everything is code only, and staff do the work by hand | Now |
| Now | travel-claims and aml-agents run in their own accounts, with staff still able to do every case by hand. Scam checks run on every bank payment. All 14 guardrails block wherever the cloud allows it | A deploy passes its checks, a wrong name brings up a warning before a payment goes, and each control in [Requirements](requirements.md) has a live result with a date |
| Next | Three companies apart on one platform, with one gateway for their APIs. Reports run on the data platform, and the old warehouse is off | One company’s role is refused live by another’s storage, every new API is in the catalogue, and nothing reads the warehouse |
| Later | The bank’s accounts are on a new core system that runs in both regions. Nothing uses old cryptography inside the group | The last product has moved, and the old core banking system is off |

aml-agents goes live in its own stages, behind its own gates ([aml-agents, Rollout](https://github.com/euginevd/aml-agents/blob/main/docs/roadmap.md#rollout)).

## 3. Fixed dates

| By | What |
| --- | --- |
| End of 2027 | Post-quantum key exchange at the public edge |
| 31 December 2027 | 80% of existing cloud accounts managed as code |
| 30 June 2028 | 95% of existing cloud accounts managed as code |
| 30 June 2028 | The data warehouse is off, because its support ends |
| End of 2028 | Post-quantum key exchange for internal traffic and signing |
| End of 2028 | Every new incident evidence record gets two signatures, the old one and a new one |
| End of 2029 | Old signing retired at the public edge |
| End of 2030 | Old signing retired everywhere |
| End of 2030 | Every evidence record still being kept has a new signature as well, and the old key stops signing |
| 30 June 2031 | The old core banking system is off, because its support ends |

## 4. Technical debt

Shortcuts taken on purpose, what each one costs until it’s fixed, and the change that clears it.

| Debt | What it costs | Cleared by |
| --- | --- | --- |
| Stand-ins for AWS’s own model gateway and agent identity service | More code for the platform team to look after | LZ-30 |
| Azure keys for Restricted data are imported, so they live inside Azure ([GEX-03](../risk/exceptions.md#gex-03)) | The group can’t hold those keys outside the cloud | LZ-33 |
| The three solutions run in Sydney only ([GEX-05](../risk/exceptions.md#gex-05)) | If all of Sydney is lost, they may miss their four hours | AWS offering what they need in Melbourne |
| Coding agents can merge their own work in aml-agents and travel-claims | A change can go in with no person looking at it | AML-08, TC-08 |
| travel-claims’ release floor sits below its own bar | A release can pass at 80% when the bar is 90% | TC-17 |

The IDs are entries in each doc’s Changes tab. The health check in [Assurance 6](assurance.md#6-health-check) looks at this list too. A shortcut that breaks a must rule also needs an exception ([Risk 5.1](../risk/exceptions.md#51-register)).

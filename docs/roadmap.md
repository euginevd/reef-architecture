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

<sub>Now runs to September 2027, next to mid 2028 and later to mid 2031. The dates are rough.</sub>

| Now | Next | Later |
| --- | --- | --- |
| **1. Switching on:** the deploy workflows, then Wiz and Illumio, then the last four guardrails (LZ-23 to LZ-25), with alerts from every cloud in Sentinel ([GEX-10](../risk/exceptions.md#gex-10)) | **The API gateway goes in** ([DEC-26](../decisions/dec-26-api-gateway.md)), and open banking moves behind it | **Quantum-safe encryption reaches internal systems,** by the end of 2028 |
| **2. The basics of governance:** duties already due come first, then night-time monitoring, clean recovery servers, supplier checks and the first independent test ([the 2027 plan](../compliance/plan.md)) | **By the end of 2027:** quantum-safe encryption starts at the public edge, and the tender for Payments and cards is out | **Payments and cards is replaced** one kind of payment at a time, before its support ends on 31 December 2029 ([the design](../designs/payments.md)) |
| **3. Reef Bank is ready for the scams rules,** which start on 1 July 2027, or 31 March if the law hasn’t changed ([Scams](../designs/scams.md)), and for the open banking change on 10 May 2027 ([Open banking](../designs/sharing.md)) | **The data warehouse moves to the new data platform,** before its support ends on 30 June 2028 ([DEC-28](../decisions/dec-28-data-warehouse.md)) | **Core banking is replaced step by step,** with the old one off by June 2031 ([DEC-27](../decisions/dec-27-core-banking.md)) |
| **4. travel-claims goes live,** the first of the AI agents, with a person approving ([DEC-29](../decisions/dec-29-first-agents.md)). UnderCover joins the platform first: its exit plan, then the last fixes for travel-claims (TC-05, TC-22 to TC-25). The bank settles build or buy for aml-agents ([GEX-14](../risk/exceptions.md#gex-14)). **Newer AI models** are tested and swapped in before today’s could end on 22 September 2027 | **aml-agents goes live in early 2028,** in shadow first, so analysts see a draft only after they’ve decided ([its journey](https://github.com/euginevd/aml-agents/blob/main/docs/journey/README.md#6-transition)) |  |
| **5. Live systems are checked** with fifteen checks ([Compliance](../compliance/baseline.md)). **Laptops of admins and staff on Critical systems are managed,** if the money for Microsoft Intune is approved ([GEX-08](../risk/exceptions.md#gex-08)) | **Everyone else’s laptops and phones are managed** |  |
|  | **Health Assist joins the platform:** its request and accounts, once health-assist has a business case (LZ-21, HA-02) |  |
|  | **Lending and customer channels are compared with their designs** ([Lending](../designs/lending.md), [Customer channels](../designs/channels.md)), and the work gets a date |  |

The numbers in brackets are entries in a Changes tab: LZ in landing-zones, TC in travel-claims and HA in health-assist.

### 2.1 Transition architectures

Each stage works by itself, so the group can stop there safely.

| Stage | What the group looks like | It’s reached when |
| --- | --- | --- |
| Today | The new platform is code only, and today’s 18 systems do the work | Now |
| Now | travel-claims runs in its own accounts, with staff still able to do every case by hand. Scam checks run on every bank payment. All 14 guardrails block wherever the cloud allows it | A deploy passes its checks, a wrong name brings up a warning before a payment goes, and each control in [Requirements](requirements.md) has a live result with a date |
| Next | Three companies apart on one platform, with one gateway for their APIs. aml-agents runs in its own accounts too. Reports run on the data platform, and the old warehouse is off | One company’s role is refused live by another’s storage, every new API is in the catalogue, and nothing reads the warehouse |
| Later | The bank’s accounts are on a new core system that runs in both regions. Nothing uses old cryptography inside the group | The last product has moved, and the old core banking system is off |

aml-agents goes live in its own stages, behind its own gates ([aml-agents, Rollout](https://github.com/euginevd/aml-agents/blob/main/docs/roadmap.md#rollout)).

## 3. Fixed dates

[Compliance 7](../compliance/deadlines.md#7-coming-up) has the dates set by law, and [Costs 3](costs.md#3-end-of-life-dates) has when each system ends. They aren’t repeated here.

| By | What |
| --- | --- |
| 31 March 2027 | The older cloud accounts are counted, and each has an owner |
| End of 2027 | Post-quantum key exchange at the public edge |
| 31 December 2027 | 80% of the older cloud accounts managed as code |
| 30 June 2028 | 95% of the older cloud accounts managed as code |
| End of 2028 | Post-quantum key exchange for internal traffic and signing |
| End of 2028 | Every new incident evidence record gets two signatures, the old one and a new one |
| End of 2029 | Old signing retired at the public edge |
| End of 2030 | Old signing and old key exchange retired everywhere |
| End of 2030 | Every evidence record still being kept has a new signature as well, and the old key stops signing |

## 4. Technical debt

Shortcuts taken on purpose, what each one costs until it’s fixed, and the change that clears it.

| Debt | What it costs | Cleared by |
| --- | --- | --- |
| Stand-ins for AWS’s own model gateway and agent identity service | More code for the platform team to look after | LZ-30 |
| travel-claims’ release floor sits below its own bar | A release can pass at 80% when the bar is 90% | TC-17 |

The IDs are entries in each doc’s Changes tab. The health check in [Assurance 6](assurance.md#6-health-check) looks at this list too. A shortcut that breaks a must rule is an exception instead, and is listed in [Risk 5.1](../risk/exceptions.md#51-register).

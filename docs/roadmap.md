# Roadmap

Where the group is now, where it’s heading, and the order of the work in between. The platform comes first, because every solution runs on it.

## 1. Current and target

The gap analysis: where the group is today, where it’s heading, and what closes each gap.

| Area | Current state | Target state | What closes the gap |
| --- | --- | --- | --- |
| Business | Agents designed for financial crime and travel claims, with none live. Health is a blueprint with no business case yet | Each runs in its company, with people deciding anything material | aml-agents, travel-claims |
| Data | Four classes defined. The split between companies is in code and tested with mocks | The split is proven live for every company | Steps 1 and 2 |
| Application | Each solution has its own repo, and most of the main systems are in the data centres | Solutions run on the platform and reach those systems over private links | Steps 1 and 2 |
| Technology | The platform is code only in all three clouds. Every change is checked and scanned, and nothing is deployed | Deployed by its own pipeline, with all 14 guardrails blocking wherever the cloud allows it | Step 3 |

The enterprise architect owns the target state and the roadmap, and checks both every quarter (*proposed*).

## 2. Steps

This is an order, not a set of dates. The platform already has the approved models, the split between companies, and what Reef Bank and UnderCover need from it. The numbers in brackets are entries in a Changes tab: LZ in landing-zones, TC in travel-claims and HA in health-assist.

1. **UnderCover:** its exit plan, then the last fixes before travel-claims runs on the platform (TC-05, TC-22 to TC-25).
2. **Health Assist:** its request and accounts, once health-assist has a business case (LZ-21, HA-02).
3. **Switching on:** the deploy workflows, then Wiz and Illumio, then the last four guardrails (LZ-23 to LZ-25).

### 2.1 Transition architectures

Each stage works by itself, so the group can stop there safely. The stages follow the three steps, and none has a date.

| Stage | What the group looks like | It’s reached when |
| --- | --- | --- |
| Today | Everything is code only, and staff do the work by hand | Now |
| 1. UnderCover on the platform | travel-claims runs in its own dev and test accounts, with handlers still able to do every claim by hand | A deploy into tcla-dev passes its checks, and its exit plan is written |
| 2. Three companies apart | Health Assist has its accounts too, and each company is refused by the others’ storage in a real cloud | One company’s role is refused live, and revoking one company’s keys leaves the rest working |
| 3. Guardrails on | Workflows run by themselves, and all 14 guardrails block wherever the cloud allows it | Each control in [Requirements](requirements.md) has a live result with a date |

aml-agents goes live in its own stages, behind its own gates ([aml-agents, Rollout](https://github.com/euginevd/aml-agents/blob/main/docs/roadmap.md#rollout)). Stage 2 waits on a business case for health-assist.

## 3. Fixed dates

| By | What |
| --- | --- |
| End of 2027 | Post-quantum key exchange at the public edge |
| 31 December 2027 | 80% of existing cloud accounts managed as code |
| 30 June 2028 | 95% of existing cloud accounts managed as code |
| End of 2028 | Post-quantum key exchange for internal traffic and signing |
| End of 2028 | Every new incident evidence record gets two signatures, the old one and a new one |
| End of 2029 | Old signing retired at the public edge |
| End of 2030 | Old signing retired everywhere |
| End of 2030 | Every evidence record still being kept has a new signature as well, and the old key stops signing |

## 4. Technical debt

Shortcuts taken on purpose, what each one costs until it’s fixed, and the change that clears it.

| Debt | What it costs | Cleared by |
| --- | --- | --- |
| Stand-ins for AWS’s own model gateway and agent identity service | More code for the platform team to look after | LZ-30 |
| Azure keys for Restricted data are imported, so they live inside Azure | The group can’t hold those keys outside the cloud | LZ-33 |
| The three solutions run in Sydney only | If all of Sydney is lost, they may miss their four hours | AWS offering what they need in Melbourne |
| Coding agents can merge their own work in aml-agents and travel-claims | A change can go in with no person looking at it | AML-08, TC-08 |
| travel-claims’ release floor sits below its own bar | A release can pass at 80% when the bar is 90% | TC-17 |

The IDs are entries in each doc’s Changes tab. The health check in [Assurance 6](assurance.md#6-health-check) looks at this list too. A shortcut that breaks a must rule also needs an exception ([Risk 5.1](../risk/exceptions.md#51-register)).

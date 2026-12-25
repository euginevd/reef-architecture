# Technology

What every company uses: the standard tools, the approved AI models, the recovery times, what the group already runs, the designs to copy and the network.

## 1. Tools

The group’s tool standards. A project uses these unless the architecture review board agrees otherwise. [Decisions, Tools](../decisions/README.md#tools) has why each was picked. Each area is a building block, and a product fills it. So a product can be swapped without changing the design. Each area links to its page in [platforms/](../platforms/README.md), which says how the shared service works across the group.

| Area | Group’s choice |
| --- | --- |
| [Identity and access](../platforms/identity.md) | Microsoft Entra ID, SailPoint for access reviews, CyberArk for privileged access and secrets. Amazon Cognito for customers ([DEC-34](../decisions/dec-34-customer-signin.md)). Microsoft Intune for laptops and phones is only proposed |
| [Integration](../platforms/integration.md) | Amazon API Gateway for APIs, and Amazon EventBridge for events |
| [Code and pipeline](../platforms/delivery.md) | GitHub with Advanced Security, Terraform, JFrog Artifactory, GitHub Copilot and Claude Code |
| [Network and edge](../platforms/network.md) | Palo Alto firewalls, Cloudflare, Illumio for older servers |
| [Detection](../platforms/monitoring.md) | Microsoft Sentinel, Wiz, Palo Alto Cortex XDR (extended detection and response), Qualys |
| [Data and keys](../platforms/keys.md), with [backup](../platforms/backup.md) | Thales, Venafi for certificates, Commvault, Microsoft Purview |
| [Operations](../platforms/operations.md), with [monitoring](../platforms/monitoring.md) for Datadog | ServiceNow, Datadog, Apptio Cloudability |

## 2. AI models

Every AI model is denied by default, for the whole group. The platform lets these through. They’re checked for where they run, and **the model risk committee hasn’t checked their suppliers or rated any of them** ([GEX-12](../risk/exceptions.md#gex-12)), so nothing new can use them for real work. The two coding agents already do.

The list names model families, such as Claude Sonnet, and not exact versions.

| Cloud | Allowed families, not rated |
| --- | --- |
| Amazon Web Services (AWS) | Claude Haiku, Claude Sonnet and Claude Opus, processed in Sydney and Melbourne |
| AWS | Amazon Titan text embeddings, for searching documents only |
| Azure | OpenAI’s GPT, and its text embeddings for searching documents. Australia East (Sydney) only |
| Google Cloud | Gemini Flash, processed in Australia |

**A new version of a family on the list:** the project team moves to it without asking the committee, once:

1. It passes the project’s own tests.
2. It’s processed in Australia, and the provider doesn’t train on the group’s content.
3. The team logs the change, and updates the agent’s entry in the inventory ([STD-026.2](../standards/std-026-agent-ownership.md)).

**A new family from a supplier already on the list** joins it once it passes the same checks.

**The model risk committee** steps in only for a new supplier, or if data would leave Australia. It still approves each AI system before its first use ([Risk 8](../risk/ai-systems.md#8-ai-systems)).

The platform blocks the rest. On AWS its code still allows exact versions only ([decision aws/0025](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/aws/0025-exact-model-versions.md)), so a new one needs a change there first.

## 3. Recovery tiers

Each workload picks a tier by how much its loss would hurt. The times are the group’s own targets for its systems.

| Tier | Back within | Data lost, at most | Tested |
| --- | --- | --- | --- |
| Critical | 15 minutes | 5 minutes | Twice a year |
| Important | 4 hours | 1 hour | Yearly |
| Standard | 24 hours | 24 hours | Yearly |

![The tier decides how Melbourne takes over](images/recovery.svg)

The platform builds the second region for the top two tiers, and each team proves with a dated test that its app meets the times.

**In the data centres,** the bank’s Critical systems run in one, with the other on standby. Nobody has shown that the standby can be back in 15 minutes ([GEX-17](../risk/exceptions.md#gex-17)).

**Tolerance levels are separate.** CPS 230 asks each APRA-regulated company to set three for every critical operation: the longest disruption it would accept, the most data it could lose, and the minimum service it would keep up in the meantime. A tier helps meet them, and doesn’t replace them. They go in [Risk 6](../risk/critical-operations.md#6-critical-operations).

## 4. Baseline

What the fictional group already runs, which is its current state. The main systems in each company are in [Application 1](application.md#1-application-portfolio).

- **Data centres:** Sydney and Melbourne, active and standby. The bank’s systems of record and UnderCover’s policy system run here, and so do the Thales key modules. Health Assist has nothing here: its own systems are bought as a service.
- **Cloud:** the landing zone is code only, so nothing runs on it yet. AWS will be the main cloud ([DEC-33](../decisions/dec-33-aws-reasons.md)). The group has older cloud accounts from before it, and nobody has counted them. That’s due by 31 March 2027 ([the 2027 plan](../compliance/plan.md)).
- **Staff systems:** Entra ID for sign-in, Microsoft 365, ServiceNow and GitHub, all as a service. Microsoft Sentinel runs in Azure.
- **Material service providers:** their register is in [Risk 7](../risk/service-providers.md#7-service-providers).

## 5. Reference architectures

They’re called [blueprints](../blueprints/README.md) here, and there are nine.

## 6. Network

The network at group level. Each cloud’s own network, its links and its addresses are in the [landing-zones network spec](https://github.com/euginevd/landing-zones/blob/main/docs/spec/network.md).

![Every way in, out and across goes through a checked point](images/network.svg)

## 7. Status

Where each technology is in its life, so nobody starts something new on one that’s on its way out. 

| Status | What it means | Which ones |
| --- | --- | --- |
| Adopt | Use it for anything new | Everything in section 1, apart from Intune, the coding agents, and Cognito at Reef Bank |
| Assess | Being looked at, so nothing new should rely on it | The AI models in section 2, until the model risk committee has checked their suppliers. Amazon Cognito at Reef Bank, until a test shows sign-in survives losing a region ([DEC-34](../decisions/dec-34-customer-signin.md)). Microsoft Intune ([GEX-08](../risk/exceptions.md#gex-08)). GitHub Copilot and Claude Code are in use, and not approved yet ([GEX-12](../risk/exceptions.md#gex-12)) |
| Hold | Keep it running, and start nothing new on it | The platform’s own stand-ins for the model gateway and agent identity service from Amazon Web Services (AWS), until LZ-30 replaces them |
| Retire | Move off it | The old core banking system, Payments and cards, and the data warehouse, by the dates in [Costs 3](costs.md#3-end-of-life-dates). BeyondTrust and HashiCorp Vault, replaced by CyberArk, which are due off by 30 June 2027 ([GEX-16](../risk/exceptions.md#gex-16)). Old cryptography, by the dates in [Roadmap 3](roadmap.md#3-fixed-dates) |

## 8. Cryptography

Where the group relies on cryptography, and what has to change before quantum computers can break today’s methods. The dates are in [Roadmap 3](roadmap.md#3-fixed-dates), and the full standard is in [landing-zones](https://github.com/euginevd/landing-zones/blob/main/docs/standards/keys-and-secrets.md).

| Where it’s used | What it protects | What changes | By |
| --- | --- | --- | --- |
| The public edge | Customers’ connections | New key exchange, then new signing | End of 2027, then end of 2029 |
| Traffic inside the group | Data moving between systems | New key exchange, then new signing. The old key exchange is turned off too | End of 2028, then end of 2030 |
| Code and image signing | Proof that code came from the pipeline | New signing methods, then the old ones go | End of 2028, then end of 2030 |
| Incident evidence signing | Proof that evidence wasn’t changed | Two signatures, then the new one only | End of 2028, then end of 2030 |
| Keys for stored data | Every database, file and backup | Not decided | The enterprise security architect sets a date by 30 June 2027 |
| Links to the data centres | Traffic between the cloud and the group’s own systems | Not decided | The enterprise security architect sets a date by 30 June 2027 |

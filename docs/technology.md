# Technology

What every company uses: the standard tools, the approved AI models, the recovery times, what the group already runs, the designs to copy and the network.

## 1. Tools

The group’s tool standards. A project uses these unless the architecture review board agrees otherwise. [Decisions 2](../decisions/README.md#tools) has why each was picked. Each area is a building block, and a product fills it. So a product can be swapped without changing the design. Each area links to its page in [platforms/](../platforms/README.md), which says how the shared service works across the group.

| Area | Group’s choice |
| --- | --- |
| [Identity and access](../platforms/identity.md) | Microsoft Entra ID, SailPoint for access reviews, CyberArk for privileged access and secrets. Amazon Cognito for customers. Microsoft Intune for laptops and phones, which the group doesn’t have yet |
| [Integration](../platforms/integration.md) | Amazon API Gateway for APIs, and Amazon EventBridge for events |
| [Code and pipeline](../platforms/delivery.md) | GitHub with Advanced Security, Terraform, JFrog Artifactory, GitHub Copilot and Claude Code |
| [Network and edge](../platforms/network.md) | Palo Alto firewalls, Cloudflare, Illumio for older servers |
| [Detection](../platforms/monitoring.md) | Microsoft Sentinel, Wiz, Palo Alto Cortex XDR (extended detection and response), Qualys |
| [Data and keys](../platforms/keys.md), with [backup](../platforms/backup.md) | Thales, Venafi for certificates, Commvault, Microsoft Purview |
| [Operations](../platforms/operations.md), with [monitoring](../platforms/monitoring.md) for Datadog | ServiceNow, Datadog, Apptio Cloudability |

## 2. AI models

Every AI model is denied by default, and only the approved ones are allowed, for the whole group. Any provider’s model can be added.

| Cloud | Approved |
| --- | --- |
| Amazon Web Services (AWS) | Claude Haiku, Sonnet and Opus, processed in Sydney and Melbourne |
| AWS | Amazon Titan text embeddings, for searching documents only |
| Azure | One OpenAI chat model and one embedding model, Australia East only |
| Google Cloud | One Gemini model |

To join the list, a model clears three checks:

1. **Data residency:** it can process Restricted data in Australia, and the provider doesn’t train on it.
2. **Model risk review:** the committee rates it and sets any limits.
3. **Evaluation bar:** the asking team shows it passes the same tests as the model it would replace.

After that any team can use it, with its own model risk sign-off for how. The platform blocks the rest.

## 3. Recovery tiers

Each workload picks a tier by how much its loss would hurt. The times are the group’s own targets for its systems.

| Tier | Back within | Data lost, at most | Tested |
| --- | --- | --- | --- |
| Critical | 15 minutes | 5 minutes | Twice a year |
| Important | 4 hours | 1 hour | Yearly |
| Standard | 24 hours | 24 hours | Yearly |

![The tier decides how Melbourne takes over](images/recovery.svg)

The platform builds the second region for the top two tiers, and each team proves with a dated test that its app meets the times.

**Tolerance levels are separate.** CPS 230 asks each APRA-regulated company to set three for every critical operation: the longest disruption it would accept, the most data it could lose, and the minimum service it would keep up in the meantime. A tier helps meet them, and doesn’t replace them. They go in [Risk 6](../risk/critical-operations.md#6-critical-operations).

## 4. Baseline

What the fictional group already runs, which is its current state. The main systems in each company are in [Application 1](application.md#1-application-portfolio).

- **Data centres:** Sydney and Melbourne, active and standby. The bank’s systems of record and UnderCover’s policy system run here, and so do the Thales key modules. Health Assist has nothing here: its own systems are bought as a service.
- **Cloud:** the landing zone, with AWS as the main cloud ([DEC-32](../decisions/dec-32-aws-main.md)).
- **Staff systems:** Entra ID for sign-in, Microsoft 365, ServiceNow and GitHub, all as a service. Microsoft Sentinel runs in Azure.
- **Material service providers:** their register is in [Risk 7](../risk/service-providers.md#7-service-providers).

## 5. Reference architectures

Ready-made designs that teams copy, called blueprints. Each one starts from something already worked out, and names the patterns and standards it uses.

| Blueprint | Use it for | Used by |
| --- | --- | --- |
| [Base](../blueprints/base.md) | Every app: accounts, access, keys, logging, backup and a budget | All three solutions |
| [Web app](../blueprints/web-app.md) | An app people open in a browser or on a phone | Open banking and lending, once built |
| [Data platform](../blueprints/data-platform.md) | Reports and analysis, with the data class applied | The data warehouse’s replacement, once built |
| [AI agent](../blueprints/ai-agent.md) | An agent that gathers and drafts, with a person approving | aml-agents, travel-claims, and health-assist once it has accounts |
| [API service](../blueprints/api-service.md) | A service other systems call, which also shares events | The account check and new core banking, once built |
| [AI assistant](../blueprints/ai-assistant.md) | Answers from the group’s own documents | health-assist, for questions about cover |
| [Critical service](../blueprints/critical-service.md) | A service that has to survive losing a region | New core banking, once built |

A team that needs something else takes its design to the review board.

## 6. Network

The network at group level. Each cloud’s own network, its links and its addresses are in the [landing-zones network spec](https://github.com/euginevd/landing-zones/blob/main/docs/spec/network.md).

![Every way in, out and across goes through a checked point](images/network.svg)

## 7. Status

Where each technology is in its life, so nobody starts something new on one that’s on its way out. 

| Status | What it means | Which ones |
| --- | --- | --- |
| Adopt | Use it for anything new | Everything in sections 1 and 2 |
| Hold | Keep it running, and start nothing new on it | The platform’s own stand-ins for the model gateway and agent identity service from Amazon Web Services (AWS), until LZ-30 replaces them |
| Retire | Move off it | The old core banking system and the data warehouse. BeyondTrust and HashiCorp Vault, replaced by CyberArk. Old cryptography, by the dates in [Roadmap 3](roadmap.md#3-fixed-dates) |

## 8. Cryptography

Where the group relies on cryptography, and what has to change before quantum computers can break today’s methods. The dates are in [Roadmap 3](roadmap.md#3-fixed-dates), and the full standard is in [landing-zones](https://github.com/euginevd/landing-zones/blob/main/docs/standards/keys-and-secrets.md).

| Where it’s used | What it protects | What changes | By |
| --- | --- | --- | --- |
| The public edge | Customers’ connections | New key exchange, then new signing | End of 2027, then end of 2029 |
| Traffic inside the group | Data moving between systems | New key exchange, then new signing | End of 2028, then end of 2030 |
| Code and image signing | Proof that code came from the pipeline | New signing methods, then the old ones go | End of 2028, then end of 2030 |
| Incident evidence signing | Proof that evidence wasn’t changed | Two signatures, then the new one only | End of 2028, then end of 2030 |
| Keys for stored data | Every database, file and backup | Nothing listed in the plan yet |  |
| Links to the data centres | Traffic between the cloud and the group’s own systems | Nothing listed in the plan yet |  |

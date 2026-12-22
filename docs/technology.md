# Technology

What every company uses: the standard tools, the approved AI models, the recovery times, what the group already runs, the designs to copy and the network.

## 1. Tools

The group’s tool standards. A project uses these unless the architecture review board agrees otherwise. [Decisions 2](../decisions/README.md#tools) has why each was picked. Each area is a building block, and a product fills it. So a product can be swapped without changing the design.

| Area | Group’s choice |
| --- | --- |
| Identity and access | Microsoft Entra ID, SailPoint for access reviews, CyberArk for privileged access and secrets |
| Code and pipeline | GitHub with Advanced Security, Terraform, JFrog Artifactory, GitHub Copilot and Claude Code |
| Network and edge | Palo Alto firewalls, Cloudflare, Illumio for older servers |
| Detection | Microsoft Sentinel, Wiz, Palo Alto Cortex XDR (extended detection and response), Qualys |
| Data and keys | Thales, Venafi for certificates, Commvault, Microsoft Purview |
| Operations | ServiceNow, Datadog, Apptio Cloudability |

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

**Tolerance levels are separate.** CPS 230 asks each APRA-regulated company to set three for every critical operation: the longest disruption it would accept, the most data it could lose, and the minimum service it would keep up in the meantime. A tier helps meet them, and doesn’t replace them.

## 4. Baseline

What the fictional group already runs, which is its current state. The main systems in each company are in [Application 1](application.md#1-application-portfolio).

- **Data centres:** Sydney and Melbourne, active and standby. The bank’s systems of record and UnderCover’s policy system run here, and so do the Thales key modules. Health Assist has nothing here.
- **Cloud:** the landing zone, with AWS carrying most of it.
- **Staff systems:** Entra ID for sign-in, Microsoft 365, ServiceNow and GitHub, all as a service. Microsoft Sentinel runs in Azure.
- **Material service providers:** AWS, Microsoft, Google, ServiceNow and each company’s core system vendors.

## 5. Reference architectures

Ready-made designs that teams copy, so each one starts from something already reviewed. The platform builds them as blueprints ([landing-zones, blueprints](https://github.com/euginevd/landing-zones/tree/main/blueprints)), and all of them are tested with mocks only.

| Reference architecture | Use it for | Used by |
| --- | --- | --- |
| [Base](../reference/base.md) | Every app: accounts, access, keys, logging, backup and a budget | All three solutions |
| [AI agent](../reference/ai-agent.md) | An agent with its own identity, a tool gateway, tracing and a kill switch | aml-agents, travel-claims, and health-assist once it has accounts |
| [Web app](../reference/web-app.md) | A private app behind the central edge | None yet |
| [Data platform](../reference/data-platform.md) | Storage and queries, with the data class applied | None yet |
| [Approved interface](../reference/approved-interface.md) | A small answer passed between two companies | The account check, which is only designed ([Application 2.1](../reference/account-check.md)) |

A team that needs something else takes its design to the review board. If a second team needs it too, it becomes a new reference architecture.

Each one has its own file in reference/, with its diagram and a link to its blueprint.

## 6. Network

The network at group level. Each cloud’s own network, its links and its addresses are in the [landing-zones network spec](https://github.com/euginevd/landing-zones/blob/main/docs/spec/network.md).

![Every way in, out and across goes through a checked point](images/network.svg)

# Security

What security has to deliver for every company, what must not happen, and who trusts whom. It starts from what the business needs protected, and traces each need down to a control and its proof.

The policy behind it is [POL-001](../policies/pol-001-information-security.md). The rules every project follows, and the security patterns, are in [Standards](standards.md), and the proof is in [Assurance](assurance.md). How one cloud enforces a rule is in the [landing-zones standards](https://github.com/euginevd/landing-zones/tree/main/docs/standards). What one app adds on top is in its own doc’s Security tab.

## 1. Position

- **Customer data comes first:** the platform is shared, but customer data stays with the company that holds it. Sharing any of it takes an approved interface.
- **Security comes from the business:** every control traces back to a risk ([Risk 4](../risk/risks.md#4-risks)) or a goal ([Context 2](context.md#2-drivers)), through a requirement.
- **The platform carries most of it:** each project gets the shared controls from day one, and adds only what its own app needs.
- **People stay in charge of AI:** agents use approved models and tools, and can be stopped ([AI standards](standards.md#ai)).
- **Someone owns it:** the CISO runs security for the group, and each company’s board stays answerable for its own.

## 2. Layers

Security works down in six layers, from the business to the proof. The method behind it is credited in [Context 5.2](context.md#52-sources). Every platform and solution has its own Security tab, so security is part of each design and not a gate at the end.

![Every control traces back to a business risk](images/security-layers.svg)

| Layer | What it answers | Where it is |
| --- | --- | --- |
| Business | What does the business need to protect? | [Context 1](context.md#1-group) to [3](context.md#3-organisation), [Risk](../risk/risks.md) and [Compliance](../compliance/obligations.md) |
| Needs | What must security deliver, and what must not happen? | [Sections 3](#3-attributes) to [5](#5-domains) |
| Rules | Which rules and guardrails apply? | [Policies](../policies/README.md), [Standards](standards.md), and the guardrails in landing-zones |
| Build | How is each rule built? | landing-zones |
| Tools | Which products do it? | [Technology 1](technology.md#1-tools), and landing-zones |
| Checks | How is it run and checked? | [Assurance](assurance.md), and the runbooks in landing-zones |

## 3. Attributes

Seven things the group needs security to deliver, in words the business would use.

### 3.1 Traceability

Each one traces from a risk or a goal, through a requirement, to its proof. How far each requirement has got is in [Requirements](requirements.md).

| Attribute | Means | Risk or goal it answers | Proved by | Requirement |
| --- | --- | --- | --- | --- |
| Separated | One company’s data never reaches another without an approved interface | Customer data mixed between companies, or trouble spreading | One company’s role is refused by another’s storage | Approved interfaces only ([REQ-01](requirements.md#req-01)), and one company can be cut off without touching the others ([REQ-06](requirements.md#req-06)) |
| Confidential | Customer data stays private and in Australia | Customer data stolen or leaked | No Confidential or Restricted data outside Sydney and Melbourne | Confidential and Restricted data stays in Sydney and Melbourne ([REQ-02](requirements.md#req-02)), and only trusted identities and networks reach it ([REQ-03](requirements.md#req-03)) |
| Controlled | Every change is reviewed, and only the pipeline makes it | Clean record with regulators | Weekly drift checks | Every change has a reason, an approver and a pipeline run ([REQ-09](requirements.md#req-09)) |
| Accountable | Every action traces to a person, pipeline or agent | Clean record with regulators | Logs complete and locked | Logs are complete, locked and kept for seven years ([REQ-10](requirements.md#req-10)) |
| Available | A lost region or provider doesn’t stop a critical operation | Service outages, or a supplier failing | Recovery tests | Workloads are back in time and critical operations stay inside their tolerance ([REQ-04](requirements.md#req-04)), with a tested exit plan for a critical workload on a material service provider ([REQ-05](requirements.md#req-05)) |
| Bounded | AI agents use only approved models and tools, and can be stopped | A model giving wrong answers people rely on | Kill switch test, yearly and after a major change | Approved models only ([REQ-07](requirements.md#req-07)), and every agent can be stopped ([REQ-08](requirements.md#req-08)) |
| Affordable | Security cost scales with risk | Lower cost to serve | Spend by environment | [REQ-11](requirements.md#req-11). Each account has a budget and alerts ([STD-046.2](../standards/std-046-application-register.md)) |

## 4. Threats

What must not happen, and the main control for each. Each solution adds the threats to its own app in its own doc.

| Threat | Main control | Attribute |
| --- | --- | --- |
| Stolen credentials | Passkeys, managed devices, no long-lived keys, read-only consoles ([PAT-004](../patterns/pat-004-zero-trust.md)) | Confidential |
| A fake email, or one that pretends to be the boss or a supplier | Email checks and faked mail refused ([STD-054.4](../standards/std-054-secure-settings.md)), training, and new bank details checked by phone ([Back office](../designs/office.md)) | Confidential |
| A supplier gets hacked | Checks before signing ([STD-042](../standards/std-042-supplier-risk.md)), narrow access, and steps to cut it off ([Incidents](../risk/incidents.md)) | Confidential |
| Default or careless settings | Approved settings, compared every month ([STD-054](../standards/std-054-secure-settings.md)) | Controlled |
| A customer’s account taken over | A passkey, and a second check for anything risky ([PAT-003](../patterns/pat-003-sign-in.md)) | Confidential |
| A change nobody approved | Only the pipeline can write | Controlled |
| A poisoned pipeline | Deploy roles trust only the main branch, and actions are pinned by commit | Controlled |
| One company reaching another | Separate accounts and keys, and inspected traffic ([STD-009](../standards/std-009-company-isolation.md)) | Separated |
| Data leaving the country | Region rules, Australian model profiles, copies to Melbourne only | Confidential |
| Data leaving the group | Data perimeter, private endpoints, one way out | Confidential |
| Lost evidence | Logs locked in accounts nobody can write to | Accountable |
| Ransomware ([RISK-09](../risk/risks.md#risk-09)) | Alerts watched, with nights still to come ([the 2027 plan](../compliance/plan.md)), separate networks, locked vaults, and a recovery account with no network path | Available |
| Someone on the inside, by accident or on purpose | Checks before they start, split duties, access that ends by itself, and Restricted data logged by name ([POL-003](../policies/pol-003-access-control.md)) | Confidential |
| Someone walks into a data centre, office or branch | Only people who need to be there get in, and visits are recorded ([POL-003](../policies/pol-003-access-control.md)). Disks are encrypted, so a stolen one is no use | Confidential |
| An agent out of control | Tool gateway policy, approved models, kill switch | Bounded |
| A flood of traffic that takes a website down | Cloudflare in front of every public app, and limits on each caller ([PAT-005](../patterns/pat-005-api-gateway.md)) | Available |
| A provider failing | Recovery tiers, a second Australian region, exit plans | Available |

**Who’s likely to try:** gangs after a ransom, scammers after customers’ money, spies working for other countries, and someone already inside.

**What these can’t stop:** a trusted identity can misuse its access, and an agent can do the wrong thing with an approved model. Region rules cover where data is created, not where an app sends it later.

## 5. Domains

Who trusts whom. Being inside the group earns no trust by itself: everything that crosses a trust boundary is checked, whichever side it starts from.

*A security domain is an area with one owner and one set of rules. Domains show where trust starts and stops.*

| Domain | What’s in it | Owner | Trusts |
| --- | --- | --- | --- |
| Group | Shared functions, such as security, risk and finance | Chief information security officer (CISO) for security | Its own staff, for their own jobs |
| Platform | The shared cloud foundation: network hub, pipeline, logs and guardrails | Head of cloud | Only its pipeline, to make changes |
| Company | One company’s people, data, keys and apps. There are three: Reef Bank, UnderCover and Health Assist | The company’s chief executive | No other company |
| Solution | One app or set of AI agents, in its own accounts | The solution team | Its own identities, and approved platform services |
| Outside | Customers, suppliers, AI model providers and the internet | Not the group | Nothing from here is trusted until it’s checked |

A solution sits inside its company, and both run on the platform.

### 5.1 Trust boundaries

What has to be true before anything crosses from one domain to another.

![Nobody is trusted until they’re checked at the line](images/trust-boundaries.svg)

| From | To | What has to be true |
| --- | --- | --- |
| Staff | Any domain | Signed in with a passkey, in a group their manager approved |
| A change | Platform or solution | Reviewed by a person, then made by the pipeline |
| One company | Another | Through an approved interface, inspected by the firewall and logged on both sides |
| The internet | A solution | Through the central edge, and never straight to the app |
| A solution | The internet | Through one inspected way out |
| An AI agent | A model or tool | Its own identity, an approved model and a registered tool |
| A supplier’s tool | The platform | A registered connector, read-only by default |

# Context

Reef Financial Group owns a bank, a travel insurance business and a health fund, and this repo holds what’s true for all three. The group, its people, its figures and the systems it runs are all fictional. The project statuses and evidence levels are real, and say what the repos hold today.

The repo is the group’s **enterprise architecture and GRC repository**. GRC is governance, risk and compliance. It’s the master copy that sits above every other repo, and they link back to it.

It’s there to show how a real financial group works, from its policies and risks down to its security architecture. A real group usually keeps its policies and risk registers in a separate library or tool. Reef keeps them beside the architecture, so anyone can follow one risk from the law to its proof ([one example](example.md)).

Each platform and solution has its own doc for its own detail. Those docs aren’t public, so [Portfolio 1](portfolio.md#1-register) links to its repo where that is, and says how far each one has got. A name and number such as “[Assurance 4](assurance.md#4-design-reviews)” means a file in docs/ and a section in it. “[Risk 3](../risk/strategy.md#3-levels)” means a section in the risk/ folder, and so on for policies/, compliance/ and templates/.

## The full picture

![Each layer sets the rules for the one below](images/layers.svg)

Each layer sets the rules for the one below. The full detail is written once, and the other docs carry a short summary where they need it. Business, data, application, technology and security are files in docs/. One gets its own doc only if it outgrows its file.

## 1. Group

| Company | What it is | Size |
| --- | --- | --- |
| Reef Financial Group | The listed holding company | Owns the other three |
| Reef Bank | A bank licensed by APRA | About 2 million customers, and A$100 billion in assets |
| UnderCover | Sells travel insurance that an outside insurer underwrites | About 40,000 claims a year |
| Health Assist | A private health fund, with hospital and extras cover | About 300,000 members |

- **Why a holding company:** trouble in one company is easier to keep away from the others, and customer deposits stay ring-fenced in the bank. The Australian Prudential Regulation Authority (APRA) calls the parent a non-operating holding company (NOHC), and authorises it.
- **Names:** these docs use the brand names. Each company tells its customers who they’re dealing with.

## 2. Drivers

**Vision:** To be the financial group Australians trust to look after their money, their trips and their health.

**Mission:** We help people save, borrow, travel and stay well, with fair products, quick answers and care for what they share with us.

Goals:

- **Easier to deal with:** quick answers, loans and claims.
- **Growth:** more customers, and new companies added without starting from scratch.
- **Lower cost to serve:** less manual work in the back office.
- **Trust:** money and personal details are safe, and customers are treated fairly.
- **Clean record with regulators:** every obligation met on time, with proof.

**Top risks:** customer data, service outages, third parties, contagion between companies, model risk with artificial intelligence (AI) included, financial crime, cyber attack and ageing systems. The risk register has each one, with its owner, level and controls ([Risk 4](../risk/risks.md#4-risks)).

**Risk appetite:** very low for customer data reaching another company. [Risk 2](../risk/appetite.md#2-appetite) has the full statement, and [Risk 3](../risk/strategy.md#3-levels) says who accepts each level of risk.

## 3. Organisation

![Who owns risk, and who approves a new project](images/organisation.svg)

- **Technology:** the chief information security officer (CISO) and the head of cloud report to the chief information officer. The head of cloud runs the group’s cloud platform.
- **Approvals:** the architecture review board (ARB) checks designs against the group’s standards. The change advisory board (CAB) approves changes to live systems, with routine ones approved in advance. The investment committee funds anything on the full path. Below that, [Approvals](approvals.md) says who does.
- **Accountability:** each company keeps its own board, which stays answerable for its information security even when it relies on a group service. The Financial Accountability Regime (FAR) names the senior executives accountable.

## 4. Constraints

The laws and rules the group works under, and which company each one applies to, are in [Compliance 1](../compliance/rules.md#1-rules). What each one asks for is in [Compliance 2](../compliance/obligations.md#2-obligations), and the deadlines for telling regulators are in [Compliance 3](../compliance/deadlines.md#3-deadlines).

### 4.1 Assumptions

What the group is relying on. If one turns out to be wrong, its owner looks at the plan again.

| Assumption | If it’s wrong | Owner |
| --- | --- | --- |
| Approved AI models can keep processing Restricted data in Australia | Agents that use Restricted data stop, and staff work by hand | Head of cloud |
| Amazon Web Services (AWS) will offer in Melbourne what the three solutions need | They stay in Sydney only. The exception for it is still a draft ([GEX-05](../risk/exceptions.md#gex-05)) | Head of cloud |
| The three companies need nearly the same controls | One landing zone no longer suits everyone, and a company may need its own | Chief information security officer (CISO) |
| UnderCover keeps selling policies that an outside insurer underwrites | It would need its own insurance licence, and APRA’s rules would apply to it directly | UnderCover’s chief executive |
| Health Assist’s agents will get a business case | health-assist stays a blueprint, and gets no accounts | Health Assist’s chief executive |
| The end of 2030 stays the date the Australian Signals Directorate (ASD) advises for leaving old cryptography | The dates in [Roadmap 3](roadmap.md#3-fixed-dates) move | CISO |

## 5. Frameworks

The group uses a small set, each for one job.

| Framework | What it’s for | Where it shows |
| --- | --- | --- |
| Enterprise architecture cycle | The order of the work, and the structure: business, data, application and technology | The files in docs/, and the landing-zones and aml-agents docs |
| Business-led security | Security that starts from what the business needs | [Security](security.md) and [Standards](standards.md) here, and the Security tab of every other doc |
| [Banking Industry Architecture Network (BIAN)](https://www.opengroup.org/bian-and-open-group-launch-practical-guide-enterprise-architecture-banking) | Standard names for what a bank does | [Business 2](business.md#2-banking-names) |
| APRA’s prudential standards | The rules that must be met | [Compliance](../compliance/rules.md) |
| Australian Signals Directorate (ASD) guidance | The security controls themselves | The platform’s guardrails, and the ten foundations in [Assurance 10](assurance.md#10-foundations) |

### 5.1 Documents

The architecture and GRC documents the group keeps, and where each one is:

| Document | Here |
| --- | --- |
| **Architecture** |  |
| Architecture principles | [Vision 1](vision.md#1-principles) |
| Standards and patterns | [Standards](standards.md) |
| Reference architectures, called blueprints here | [Blueprints](../blueprints/README.md) |
| Solution designs | [Designs](../designs/README.md) |
| Shared services | [Platforms](../platforms/README.md) |
| Application inventory | [Systems](../systems/README.md) |
| Business goals and drivers | [Context 2](#2-drivers) |
| Architecture vision | [Vision](vision.md) and [Roadmap 1](roadmap.md#1-current-and-target) |
| Architecture definition | [Business](business.md), [Data](data.md), [Application](application.md) and [Technology](technology.md), with the current and target state in [Roadmap 1](roadmap.md#1-current-and-target) |
| Security architecture | [Security](security.md), [Standards](standards.md) and [Assurance 10](assurance.md#10-foundations) |
| Requirements specification | [Requirements](requirements.md) |
| Roadmap | [Roadmap](roadmap.md) |
| Compliance assessment | [Assurance 4](assurance.md#4-design-reviews) |
| Organisation model | [Context 3](#3-organisation) and [Roles](roles.md) |
| Decisions and solutions | [Decisions](../decisions/README.md) and [Portfolio](portfolio.md) |
| Capability map and maturity | [Business 1](business.md#1-capabilities) and [1.1](business.md#11-maturity) |
| Stakeholder map and metamodel | [Context 5.3](#53-stakeholders) and [5.4](#54-metamodel) |
| Data model, data by system and interfaces | [Data 6](data.md#6-data-model) and [7](data.md#7-data-by-system), and [Application 3](application.md#3-interfaces) |
| Technology status and cryptography | [Technology 7](technology.md#7-status) and [8](technology.md#8-cryptography) |
| Building blocks | [Technology 1](technology.md#1-tools) |
| **Governance, risk and compliance** |  |
| Policies | [Policies](../policies/README.md) |
| Risk management strategy and risk appetite statement | [Risk 1](../risk/strategy.md#1-strategy) to [3](../risk/strategy.md#3-levels) |
| Registers of risks, exceptions, critical operations, service providers and AI systems | [Risk 4](../risk/risks.md#4-risks) to [8](../risk/ai-systems.md#8-ai-systems) |
| Obligations, regulator deadlines and the accountability map | [Compliance 1](../compliance/rules.md#1-rules) to [4](../compliance/accountability.md#4-accountability) |
| Control testing plan and evidence | [Compliance 5](../compliance/testing.md#5-testing) and [6](../compliance/testing.md#6-evidence) |
| Quarterly report to the board | [Board report](../risk/board-report.md) |
| Forms, such as a privacy impact assessment | [Templates](../templates/README.md) |

**Left out:** architecture contracts, statements of work, a communications plan and change requests. Docs kept by one person don’t need them, and GitHub issues and pull requests already record who agreed to what.

**Kept elsewhere:** capital, liquidity, credit, pay and board papers. A real bank has them, but they belong to finance and the company secretary and don’t shape a design.

### 5.2 Sources

The ideas in the first two rows of [section 5](#5-frameworks) come from these. They’re credited here, and named nowhere else in the group’s docs.

- **Enterprise architecture cycle:** [the TOGAF® Standard](https://pubs.opengroup.org/pocket-guides/togaf-pocket-guide/main/chap07.html) and its [security guide](https://pubs.opengroup.org/togaf-standard/integrating-risk-and-security/index.html), The Open Group.
- **Business-led security:** [SABSA®](https://sabsa.org), The SABSA Institute.

TOGAF is a registered trademark of The Open Group. SABSA is a registered trade mark of The SABSA Institute C.I.C. Neither one has reviewed or endorsed these docs.

The checks on principles, conditions, records, change impact and the monthly health check borrow ideas from [ArcKit](https://github.com/tractorjuice/arc-kit), an open source set of architecture templates, in our own words.

### 5.3 Stakeholders

Who has an interest in the design, and the part that answers their concern.

| Stakeholder | Their concern | Their view |
| --- | --- | --- |
| Company boards and chief executives | What risk they’re accepting, and whether obligations are met | [Section 2](#2-drivers), the [board report](../risk/board-report.md), [Risk 2](../risk/appetite.md#2-appetite) to [4](../risk/risks.md#4-risks), and [Compliance 1](../compliance/rules.md#1-rules) to [4](../compliance/accountability.md#4-accountability) |
| Chief risk officer and internal audit | Whether every control has a reason and proof | [Risk](../risk/strategy.md), [Compliance](../compliance/rules.md) and [Requirements](requirements.md), then [Assurance 2](assurance.md#2-evidence-levels) and [10](assurance.md#10-foundations) |
| Privacy officer | Whether people’s details are used fairly, and kept apart | [POL-009](../policies/pol-009-privacy.md), [Data](data.md) and the [privacy impact assessment](../templates/privacy-impact.md) |
| Chief information officer | What to build, in what order, and what it leaves behind | [Business 1](business.md#1-capabilities), [Application 1](application.md#1-application-portfolio) and [Roadmap](roadmap.md) |
| CISO | Whether security follows from what the business needs | [POL-001](../policies/pol-001-information-security.md), [Security](security.md), [Standards](standards.md) and [Assurance 10](assurance.md#10-foundations) |
| Head of cloud | What the platform has to offer each company | [Technology](technology.md) and [Requirements](requirements.md), then landing-zones |
| Solution architects | The rules, tools and patterns to start from | [Portfolio 2](portfolio.md#2-adding-one), then [Blueprints](../blueprints/README.md), [Standards](standards.md) and [Templates](../templates/README.md) |
| Coding agents | Exact rules, with no guessing | [Section 5.4](#54-metamodel), [AGENTS.md](../AGENTS.md) and [Standards](standards.md) |

### 5.4 Metamodel

What the docs describe, and how each thing links to the rest. People and coding agents check these links, so nothing is left hanging.

| Thing | Links to | Kept in |
| --- | --- | --- |
| Law or rule | The companies it applies to, and its obligations | [Compliance 1](../compliance/rules.md#1-rules) |
| Obligation | An owner, what covers it, its proof and any gap | [Compliance 2](../compliance/obligations.md#2-obligations) |
| Policy | An owner, an approver, the risks it handles, the rules it answers to and the standards under it | [Policies](../policies/README.md) |
| Goal | One or more requirements | [Section 2](#2-drivers) |
| Risk | An owner, a level, its controls, and the policies and requirements that answer it | [Risk 4](../risk/risks.md#4-risks) |
| Requirement | A control, an owner and a test | [Requirements](requirements.md) |
| Principle | A check, and any exceptions to it | [Vision 1](vision.md#1-principles) and [1.1](vision.md#11-checks) |
| Standard | Its policy, the requirement it checks, and any exceptions to it | [Standards](standards.md), each policy, and [Requirements 1](requirements.md#1-coverage) |
| Pattern | The standards it meets | [Standards](standards.md#patterns) |
| Blueprint | The patterns and standards it uses, and who uses it | [Blueprints](../blueprints/README.md) |
| Design | Its blueprint, patterns, standards, owner and the obligations it meets | [Designs](../designs/README.md) |
| Exception | One rule, one place, an owner and an end date | [Risk 5](../risk/exceptions.md#5-exceptions) |
| Critical operation | A company, its systems, its suppliers and its tolerance levels | [Risk 6](../risk/critical-operations.md#6-critical-operations) |
| Service provider | The operations that rely on it, and its exit plan | [Risk 7](../risk/service-providers.md#7-service-providers) |
| Capability | The company, and the application that covers it | [Business 1](business.md#1-capabilities) |
| Value stream | The capabilities it uses, in order | [Business 3](business.md#3-value-streams) |
| Application | An owner, its data, its recovery tier and where it runs | [Application 1](application.md#1-application-portfolio), and each solution’s doc |
| Data set | A company, a class and a data owner | [Data 1](data.md#1-classes) and [5](data.md#5-data-owners) |
| Interface | The two companies, the consent and the sign-off | [Application 2](application.md#2-sharing-between-companies) |
| Decision | What it replaces, and what’s built on it | [Decisions](../decisions/README.md), and each doc’s Decisions tab |
| Debt | What it costs, and the change that clears it | [Roadmap 4](roadmap.md#4-technical-debt) |

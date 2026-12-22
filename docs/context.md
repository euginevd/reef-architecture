# Context

*As at 22 December 2026.*

Reef Financial Group owns a bank, a travel insurance business and a health fund, and this repo holds what’s true for all three. The group, its people, its figures and the systems it runs are all fictional. The project statuses and evidence levels are real, and say what the repos hold today.

Each platform and solution has its own doc for its own detail, and the table below links to them all. A name and number such as “[Assurance 3](assurance.md#3-regulator-deadlines)” means a file in docs/ and a section in it.

## The full picture

![Each layer sets the rules for the one below](images/layers.svg)

Each layer sets the rules for the one below. The full detail is written once, and the other docs carry a short summary where they need it. Business, data, application, technology and security are files in docs/. One gets its own doc only if it outgrows its file.

| Layer | Doc | Status |
| --- | --- | --- |
| Enterprise | This repo | Written |
| Platform | [landing-zones](https://claude.ai/artifact/TwWnHKKDefmpStFa1xnZZ1) | Written |
| Solution | [aml-agents](https://claude.ai/artifact/Fb4zjDzhUVSXagVvRY1TP2) | Written |
| Solution | [travel-claims](https://claude.ai/artifact/YWBhRuiXXaULYKVZiWBqaP) | Written |
| Solution | [health-assist](https://claude.ai/artifact/9PmUSCd4PTgq8BbdZEk3Lm) | Written, with no business case yet |
| Solution | [arch-desk](https://claude.ai/artifact/YYEEVSVYDqPtZwpaLnCQXT) | Written |

## 1. Group

![One listed group, three companies, one shared platform](images/big-picture.svg)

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

Top risks:

- **Customer data:** stolen, leaked, or mixed between companies.
- **Service outages:** payments or claims down for longer than their limit.
- **Third parties:** a material service provider, meaning a supplier that a critical operation relies on, fails or changes its terms.
- **Contagion:** a problem in one company spreads to another.
- **Model risk:** a model, artificial intelligence (AI) included, gives wrong answers that people rely on.

**Risk appetite:** very low for customer data reaching another company, with no sharing unless it’s lawful and approved. It’s low for data, security and outages, and moderate for change that’s tested and can be undone. Each company adds its own. Who accepts each level of risk is in [Assurance 8](assurance.md#8-risk-levels).

## 3. Organisation

![Who owns risk, and who approves a new project](images/organisation.svg)

- **Technology:** the chief information security officer (CISO) and the head of cloud report to the chief information officer. The head of cloud runs the group’s cloud platform.
- **Approvals:** the architecture review board (ARB) checks designs against the group’s standards. The change advisory board (CAB) approves changes to live systems, with routine ones approved in advance.
- **Accountability:** each company keeps its own board, which stays answerable for its information security even when it relies on a group service. The Financial Accountability Regime (FAR) names the senior executives accountable.

## 4. Constraints

The rules the group works under, and who they apply to.

| Rule | Reef Bank | UnderCover | Health Assist |
| --- | --- | --- | --- |
| Cross-industry Prudential Standard (CPS) 230, APRA’s operational risk rule | Yes | Through the group and its underwriter | Yes |
| CPS 234, APRA’s information security rule | Yes | Through the group and its underwriter | Yes |
| Financial Accountability Regime | Yes | No, unless it becomes material to the parent | Yes |
| Privacy Act 1988 | Yes | Yes, medical claims are sensitive | Yes, nearly everything is sensitive |
| Anti-money laundering and counter-terrorism financing (AML/CTF) Act | Yes | No | No |

- **The parent counts too:** CPS 230 applies to an authorised NOHC. As head of the group, the parent has to see that it’s applied appropriately across every company, including those APRA doesn’t regulate. So the shared platform and the big cloud providers are managed like material service providers.
- **Data stays apart:** companies can’t share sensitive information such as health data with each other, health data never feeds pricing, and the bank’s suspicious matter data stays with its AML team, because letting a customer find out (tipping off) is an offence.
- **Automated decisions:** since 10 December 2026, each privacy policy must say which decisions a computer makes or helps with, where they could significantly affect a person.

The deadlines for telling regulators are in [Assurance 3](assurance.md#3-regulator-deadlines).

### 4.1 Assumptions

What the group is relying on. If one turns out to be wrong, its owner looks at the plan again. The owners are proposed.

| Assumption | If it’s wrong | Owner |
| --- | --- | --- |
| Approved AI models can keep processing Restricted data in Australia | Agents that use Restricted data stop, and staff work by hand | Head of cloud |
| Amazon Web Services (AWS) will offer in Melbourne what the three solutions need | They stay in Sydney only, which is an accepted risk today | Head of cloud |
| The three companies need nearly the same controls | One landing zone no longer suits everyone, and a company may need its own | Chief information security officer (CISO) |
| UnderCover keeps selling policies that an outside insurer underwrites | It would need its own insurance licence, and APRA’s rules would apply to it directly | UnderCover’s chief executive |
| Health Assist’s agents will get a business case | health-assist stays a blueprint, and gets no accounts | Health Assist’s chief executive |
| The end of 2030 stays the date the Australian Signals Directorate (ASD) advises for leaving old cryptography | The dates in [Roadmap 3](roadmap.md#3-fixed-dates) move | CISO |

## 5. Frameworks

The group uses a small set, each for one job.

| Framework | What it’s for | Where it shows |
| --- | --- | --- |
| Enterprise architecture cycle | The order of the work, and the structure: business, data, application and technology | The files in docs/, and the landing-zones and aml-agents docs |
| Business-led security | Security that starts from what the business needs | [Security](security.md) and [Standards](../README.md#standards) here, and the Security tab of every other doc |
| [Banking Industry Architecture Network (BIAN)](https://www.opengroup.org/bian-and-open-group-launch-practical-guide-enterprise-architecture-banking) | Standard names for what a bank does | [Business 2](business.md#2-banking-names) |
| APRA’s prudential standards | The rules that must be met | [Section 4](#4-constraints) and [Assurance](assurance.md) |
| Australian Signals Directorate (ASD) guidance | The security controls themselves | The platform’s guardrails, and the ten foundations in [Assurance 10](assurance.md#10-foundations) |

### 5.1 Documents

The architecture documents the group keeps, and where each one is:

| Document | Here |
| --- | --- |
| Architecture principles | [Vision 1](vision.md#1-principles) |
| Business goals and drivers | [Context 2](#2-drivers) |
| Architecture vision | [Vision](vision.md) and [Roadmap 1](roadmap.md#1-current-and-target) |
| Architecture definition | [Business](business.md), [Data](data.md), [Application](application.md) and [Technology](technology.md), with the current and target state in [Roadmap 1](roadmap.md#1-current-and-target) |
| Security architecture | [Security](security.md), [Standards](../README.md#standards) and [Assurance 7 to 11](assurance.md#7-security-checks) |
| Requirements specification | [Requirements](requirements.md) |
| Roadmap | [Roadmap](roadmap.md) |
| Compliance assessment | [Assurance 4](assurance.md#4-design-reviews) |
| Organisation model | [Context 3](#3-organisation) and [Roles](roles.md) |
| Repository of standards and solutions | [Standards](../README.md#standards), [Technology 1](technology.md#1-tools), [Portfolio](portfolio.md) and [Decisions](../decisions/README.md) |
| Capability map and maturity | [Business 1](business.md#1-capabilities) and [1.1](business.md#11-maturity) |
| Stakeholder map and metamodel | [Context 5.3](#53-stakeholders) and [5.4](#54-metamodel) |
| Building blocks and reference architectures | [Technology 1](technology.md#1-tools) and [5](technology.md#5-reference-architectures) |

**Left out:** architecture contracts, statements of work, a communications plan and change requests. Docs kept by one person don’t need them, and GitHub issues and pull requests already record who agreed to what.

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
| Company boards and chief executives | What risk they’re accepting, and whether obligations are met | [Section 2](#2-drivers), and [Assurance 3](assurance.md#3-regulator-deadlines), [5](assurance.md#5-sign-off) and [8](assurance.md#8-risk-levels) |
| Chief risk officer and internal audit | Whether every control has a reason and proof | [Requirements](requirements.md), and [Assurance 2](assurance.md#2-evidence-levels), [7](assurance.md#7-security-checks) and [10](assurance.md#10-foundations) |
| Chief information officer | What to build, in what order, and what it leaves behind | [Business 1](business.md#1-capabilities), [Application 1](application.md#1-application-portfolio) and [Roadmap](roadmap.md) |
| CISO | Whether security follows from what the business needs | [Security](security.md), [Standards](../README.md#standards) and [Assurance 7 to 11](assurance.md#7-security-checks) |
| Head of cloud | What the platform has to offer each company | [Technology](technology.md) and [Requirements](requirements.md), then landing-zones |
| Solution architects | The rules, tools and patterns to start from | [Vision](vision.md), [Standards](../README.md#standards), [Technology](technology.md) and [Portfolio 2](portfolio.md#2-adding-one) |
| Coding agents | Exact rules, with no guessing | [Section 5.4](#54-metamodel), [AGENTS.md](../AGENTS.md) and [Standards](../README.md#standards) |

### 5.4 Metamodel

What the docs describe, and how each thing links to the rest. People and coding agents check these links, so nothing is left hanging.

| Thing | Links to | Kept in |
| --- | --- | --- |
| Goal or risk | One or more requirements | [Section 2](#2-drivers) |
| Requirement | A control, an owner and a test | [Requirements](requirements.md) |
| Principle | A check, and any exceptions to it | [Vision 1](vision.md#1-principles) and [1.1](vision.md#11-checks) |
| Standard or pattern | The requirement it checks, and any exceptions to it | [Standards](../README.md#standards), [Application 2](application.md#2-sharing-between-companies) and [Requirements 1](requirements.md#1-coverage) |
| Capability | The company, and the application that covers it | [Business 1](business.md#1-capabilities) |
| Value stream | The capabilities it uses, in order | [Business 3](business.md#3-value-streams) |
| Application | An owner, its data, its recovery tier and where it runs | [Application 1](application.md#1-application-portfolio), and each solution’s doc |
| Data set | A company, a class and a data owner | [Data 1](data.md#1-classes) and [5](data.md#5-data-owners) |
| Interface | The two companies, the consent and the sign-off | [Application 2](application.md#2-sharing-between-companies) |
| Decision | What it replaces, and what’s built on it | Each doc’s Decisions tab |
| Debt | What it costs, and the change that clears it | [Roadmap 4](roadmap.md#4-technical-debt) |

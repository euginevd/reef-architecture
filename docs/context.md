# Context

*As at 22 December 2026.*

Reef Financial Group owns a bank, a travel insurance business and a health fund, and this repo holds what’s true for all three. The group, its people, its figures and the systems it runs are all fictional. The project statuses and evidence levels are real, and say what the repos hold today.

Each platform and solution has its own doc for its own detail, and the table below links to them all. A name and number such as “Assurance 3” means a file in docs/ and a section in it.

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

**Risk appetite:** very low for customer data reaching another company, with no sharing unless it’s lawful and approved. It’s low for data, security and outages, and moderate for change that’s tested and can be undone. Each company adds its own. Who accepts each level of risk is in Assurance 8.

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

The deadlines for telling regulators are in Assurance 3.

### 4.1 Assumptions

What the group is relying on. If one turns out to be wrong, its owner looks at the plan again. The owners are proposed.

| Assumption | If it’s wrong | Owner |
| --- | --- | --- |
| Approved AI models can keep processing Restricted data in Australia | Agents that use Restricted data stop, and staff work by hand | Head of cloud |
| Amazon Web Services (AWS) will offer in Melbourne what the three solutions need | They stay in Sydney only, which is an accepted risk today | Head of cloud |
| The three companies need nearly the same controls | One landing zone no longer suits everyone, and a company may need its own | Chief information security officer (CISO) |
| UnderCover keeps selling policies that an outside insurer underwrites | It would need its own insurance licence, and APRA’s rules would apply to it directly | UnderCover’s chief executive |
| Health Assist’s agents will get a business case | health-assist stays a blueprint, and gets no accounts | Health Assist’s chief executive |
| The end of 2030 stays the date the Australian Signals Directorate (ASD) advises for leaving old cryptography | The dates in Roadmap 3 move | CISO |

## 5. Frameworks

The group uses a small set, each for one job.

| Framework | What it’s for | Where it shows |
| --- | --- | --- |
| Enterprise architecture cycle | The order of the work, and the structure: business, data, application and technology | The files in docs/, and the landing-zones and aml-agents docs |
| Business-led security | Security that starts from what the business needs | Security and Standards here, and the Security tab of every other doc |
| [Banking Industry Architecture Network (BIAN)](https://www.opengroup.org/bian-and-open-group-launch-practical-guide-enterprise-architecture-banking) | Standard names for what a bank does | Business 2 |
| APRA’s prudential standards | The rules that must be met | Section 4 and Assurance |
| Australian Signals Directorate (ASD) guidance | The security controls themselves | The platform’s guardrails, and the ten foundations in Assurance 10 |

### 5.1 Documents

The architecture documents the group keeps, and where each one is:

| Document | Here |
| --- | --- |
| Architecture principles | Vision 1 |
| Business goals and drivers | Context 2 |
| Architecture vision | Vision and Roadmap 1 |
| Architecture definition | Business, Data, Application and Technology, with the current and target state in Roadmap 1 |
| Security architecture | Security, Standards and Assurance 7 to 11 |
| Requirements specification | Requirements |
| Roadmap | Roadmap |
| Compliance assessment | Assurance 4 |
| Organisation model | Context 3 and Roles |
| Repository of standards and solutions | Standards, Technology 1, Portfolio and Decisions |
| Capability map and maturity | Business 1 and 1.1 |
| Stakeholder map and metamodel | Context 5.3 and 5.4 |
| Building blocks and reference architectures | Technology 1 and 5 |

**Left out:** architecture contracts, statements of work, a communications plan and change requests. Docs kept by one person don’t need them, and GitHub issues and pull requests already record who agreed to what.

### 5.2 Sources

The ideas in the first two rows of section 5 come from these. They’re credited here, and named nowhere else in the group’s docs.

- **Enterprise architecture cycle:** [the TOGAF® Standard](https://pubs.opengroup.org/pocket-guides/togaf-pocket-guide/main/chap07.html) and its [security guide](https://pubs.opengroup.org/togaf-standard/integrating-risk-and-security/index.html), The Open Group.
- **Business-led security:** [SABSA®](https://sabsa.org), The SABSA Institute.

TOGAF is a registered trademark of The Open Group. SABSA is a registered trade mark of The SABSA Institute C.I.C. Neither one has reviewed or endorsed these docs.

The checks on principles, conditions, records, change impact and the monthly health check borrow ideas from [ArcKit](https://github.com/tractorjuice/arc-kit), an open source set of architecture templates, in our own words.

### 5.3 Stakeholders

Who has an interest in the design, and the part that answers their concern.

| Stakeholder | Their concern | Their view |
| --- | --- | --- |
| Company boards and chief executives | What risk they’re accepting, and whether obligations are met | Section 2, and Assurance 3, 5 and 8 |
| Chief risk officer and internal audit | Whether every control has a reason and proof | Requirements, and Assurance 2, 7 and 10 |
| Chief information officer | What to build, in what order, and what it leaves behind | Business 1, Application 1 and Roadmap |
| CISO | Whether security follows from what the business needs | Security, Standards and Assurance 7 to 11 |
| Head of cloud | What the platform has to offer each company | Technology and Requirements, then landing-zones |
| Solution architects | The rules, tools and patterns to start from | Vision, Standards, Technology and Portfolio 2 |
| Coding agents | Exact rules, with no guessing | Section 5.4, [AGENTS.md](../AGENTS.md) and Standards |

### 5.4 Metamodel

What the docs describe, and how each thing links to the rest. People and coding agents check these links, so nothing is left hanging.

| Thing | Links to | Kept in |
| --- | --- | --- |
| Goal or risk | One or more requirements | Section 2 |
| Requirement | A control, an owner and a test | Requirements |
| Principle | A check, and any exceptions to it | Vision 1 and 1.1 |
| Standard or pattern | The requirement it checks, and any exceptions to it | Standards, Application 2 and Requirements 1 |
| Capability | The company, and the application that covers it | Business 1 |
| Value stream | The capabilities it uses, in order | Business 3 |
| Application | An owner, its data, its recovery tier and where it runs | Application 1, and each solution’s doc |
| Data set | A company, a class and a data owner | Data 1 and 5 |
| Interface | The two companies, the consent and the sign-off | Application 2 |
| Decision | What it replaces, and what’s built on it | Each doc’s Decisions tab |
| Debt | What it costs, and the change that clears it | Roadmap 4 |

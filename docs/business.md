# Business

What the group does, and which platform or solution covers each part.

## 1. Capabilities

The business capability map: what the group has to be able to do, whoever does it and whatever system they use.

![Every platform and solution delivers a named capability](images/capabilities.svg)

Every new project names the capability it serves. It doesn’t need a new company: a lending or payments project would belong to Reef Bank, under the same rules as aml-agents.

### 1.1 Maturity

The same map as a heat map, showing how well each capability works today and where it needs to be. The ratings are for the companies to agree.

- **Basic:** mostly by hand, or done differently each time.
- **Steady:** done the same way each time, with the right tools.
- **Strong:** measured, and improved from the results.

| Capability | Company | Systems | Current | Target | What moves it |
| --- | --- | --- | --- | --- | --- |
| Onboarding and identity | Reef Bank | [Customer records](../systems/customer-records.md) | Steady | Strong | One checked record that every bank system reads |
| Deposits | Reef Bank | [Core banking](../systems/core-banking.md) | Steady | Strong | New core banking, one product at a time ([DEC-27](../decisions/dec-27-core-banking.md)) |
| Lending | Reef Bank | [Lending](../systems/lending.md) | Steady | Strong | The [lending design](../designs/lending.md), then loan accounts on new core banking |
| Payments and cards | Reef Bank | [Payments and cards](../systems/payments.md) | Steady | Strong | Scam checks and faster reversals ([Scams](../designs/scams.md)). The system itself stays until it’s replaced, by the end of 2029 ([DEC-30](../decisions/dec-30-own-centres.md)) |
| Customer service | Reef Bank | [Digital banking](../systems/digital-banking.md), [Contact centre](../systems/contact-centre.md) | Steady | Strong | One sign-in with a second check ([Customer channels](../designs/channels.md)) |
| Data sharing | Reef Bank | None yet | Basic | Steady | [Open banking](../designs/sharing.md) |
| Financial crime | Reef Bank | [Financial crime systems](../systems/financial-crime.md), [aml-agents](../systems/aml-agents.md) | Basic | Strong | aml-agents, and the scams design |
| Claims | UnderCover | [Policy system](../systems/policy-system.md), [travel-claims](../systems/travel-claims.md) | Basic | Strong | travel-claims |
| Policy sales, customer service and underwriter liaison | UnderCover | [Policy system](../systems/policy-system.md), [UnderCover website](../systems/undercover-website.md), [Contact centre](../systems/contact-centre.md) | Steady | Steady | Nothing planned |
| Extras claims | Health Assist | [Health claims system](../systems/health-claims.md) | Basic | Strong | health-assist, once it has a business case |
| Hospital claims | Health Assist | [Health claims system](../systems/health-claims.md) | Basic | Steady | health-assist prepares the evidence, and people decide |
| Membership and customer service | Health Assist | [Member system](../systems/member-system.md), [Member app](../systems/member-app.md), [Contact centre](../systems/contact-centre.md) | Basic | Steady | health-assist, for questions about cover |
| Provider management | Health Assist | [Health claims system](../systems/health-claims.md) | Steady | Steady | Nothing planned |
| Cloud platform and AI platform | Group | [landing-zones](../platforms/README.md) | Basic | Strong | landing-zones |
| Integration | Group | [API gateway and events](../platforms/integration.md) | Basic | Steady | The gateway ([DEC-26](../decisions/dec-26-api-gateway.md)) |
| Data platform | Group | [Data warehouse](../systems/data-warehouse.md) | Basic | Strong | The data warehouse’s move to the new platform ([DEC-28](../decisions/dec-28-data-warehouse.md)) |
| Security | Group | [Monitoring](../platforms/monitoring.md), [identity](../platforms/identity.md) | Steady | Strong | The path to 3 in [Assurance 10](assurance.md#10-foundations) |
| Software delivery | Group | [GitHub](../systems/github.md) | Steady | Strong | The landing-zones workflows, once they’re on |
| IT operations | Group | [ServiceNow](../systems/servicenow.md) | Steady | Steady | Nothing planned |
| Finance, risk, legal, people, procurement and audit | Group | [Finance system](../systems/finance-system.md), [People system](../systems/people-system.md) | Steady | Steady | Nothing planned |

## 2. Banking names

Reef Bank maps its capabilities to the standard names from the Banking Industry Architecture Network (BIAN), called service domains, so its map can be compared with any other bank’s. These are the closest matches:

| Reef Bank capability | BIAN service domains |
| --- | --- |
| Deposits | Current Account, Savings Account, Term Deposit |
| Lending | Consumer Loan, Mortgage Loan, Corporate Loan |
| Payments and cards | Payment Order Initiation, Payment Settlement, Payment Confirmation |
| Financial crime | Fraud Evaluation, Fraud Diagnosis, Fraud Resolution. The lists checked have no domain named for money laundering, so the group keeps its own name |

Onboarding, customer service and data sharing haven’t been matched yet. The first three rows are from [BIAN 14.0](https://bian.org/wp-content/uploads/2026/02/BIAN-v14.0-Release-Notes-v1.0_-Final-Version.pdf). The last is from the [BIAN 10.0 list](https://bian.org/servicelandscape-10-0-0/views/view_51974.html), because the 14.0 notes don’t mention those domains.

BIAN covers banking only, so UnderCover and Health Assist use their own plain names.

## 3. Value streams

The steps from a request to a result someone values. These are the three the solutions change.

| Value stream | Starts with | Steps | Ends with | Capabilities |
| --- | --- | --- | --- | --- |
| Suspicious alert to decision | Monitoring raises an alert | Gather evidence, draft, check, decide, lodge | A report with the Australian Transaction Reports and Analysis Centre (AUSTRAC), or a closed alert with its reason | Financial crime |
| Travel claim to payment | A customer lodges a claim | Check for planted instructions, assess cover, work out the payout, pay or refer | Money paid, or a reason and a way to ask for a review | Claims |
| Health claim to payment | A member sends an invoice | Read the invoice, check the cover, work out the benefit, pay or refer | The benefit paid, or a reason and a person to ask | Extras claims, hospital claims |

A person decides every alert, every hospital claim, and any claim that’s large, declined or in doubt. Each solution’s doc has the full process, in its Business tab.

## 4. Operating model

The group shares its technology and its rules. Each company keeps its own customers, data and risk.

| Work | Group | Each company |
| --- | --- | --- |
| Strategy and goals | Sets the group’s goals | Sets its own within them |
| Architecture | Sets principles, standards and tools, and reviews designs | Owns the design of its solutions |
| Cloud platform | Builds and runs it for everyone | Runs its own apps on it |
| Security | Sets the rules, and watches for attacks | Meets the rules inside its apps |
| Data | Sets the classes and the rules | Owns its data, and shares only through an approved interface |
| Risk | Sets the appetite and checks it | Accepts its own, and its board answers for it |
| Regulators | Sends the agreement and offshoring notices, and anything for the ASX | Sends the rest |
| AI | Approves the models and the policy | Decides how its agents use them, and what a person decides |

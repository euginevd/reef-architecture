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

| Capability | Company | Current | Target | What moves it |
| --- | --- | --- | --- | --- |
| Financial crime | Reef Bank | Basic | Strong | aml-agents |
| Deposits | Reef Bank | Steady | Strong | New core banking, one product at a time ([DEC-27](../decisions/dec-27-core-banking.md)) |
| Lending | Reef Bank | Steady | Strong | The [lending design](../designs/lending.md), then loan accounts on new core banking |
| Payments | Reef Bank | Steady | Strong | Scam checks and faster reversals ([Scams](../designs/scams.md)). The system itself stays for now ([DEC-30](../decisions/dec-30-own-centres.md)) |
| Claims | UnderCover | Basic | Strong | travel-claims |
| Policy sales, customer service and underwriter liaison | UnderCover | Steady | Steady | Nothing planned |
| Extras claims | Health Assist | Basic | Strong | health-assist, once it has a business case |
| Membership | Health Assist | Basic | Steady | health-assist, for questions about cover |
| Hospital claims | Health Assist | Basic | Steady | health-assist prepares the evidence, and people decide |
| Provider management | Health Assist | Steady | Steady | Nothing planned |
| Cloud platform and AI platform | Group | Basic | Strong | landing-zones |
| Security | Group | Steady | Strong | The path to 3 in [Assurance 10](assurance.md#10-foundations) |
| Software delivery | Group | Steady | Strong | The landing-zones workflows, once they’re on |
| Data platform | Group | Basic | Strong | The data warehouse’s move to the new platform ([DEC-28](../decisions/dec-28-data-warehouse.md)) |
| IT operations | Group | Steady | Steady | Nothing planned |
| Finance, risk, legal, people, procurement and audit | Group | Steady | Steady | Nothing planned |

## 2. Banking names

Reef Bank maps its capabilities to the standard names from the Banking Industry Architecture Network (BIAN), called service domains, so its map can be compared with any other bank’s. These are the closest matches:

| Reef Bank capability | BIAN service domains |
| --- | --- |
| Deposits | Current Account, Savings Account, Term Deposit |
| Lending | Consumer Loan, Mortgage Loan, Corporate Loan |
| Payments | Payment Order Initiation, Payment Settlement, Payment Confirmation |
| Financial crime | Fraud Evaluation, Fraud Diagnosis, Fraud Resolution. The lists checked have no domain named for money laundering, so the group keeps its own name |

The first three rows are from [BIAN 14.0](https://bian.org/wp-content/uploads/2026/02/BIAN-v14.0-Release-Notes-v1.0_-Final-Version.pdf). The last is from the [BIAN 10.0 list](https://bian.org/servicelandscape-10-0-0/views/view_51974.html), because the 14.0 notes don’t mention those domains.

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
| Regulators | Sends the agreement and offshoring notices | Sends the rest |
| AI | Approves the models and the policy | Decides how its agents use them, and what a person decides |

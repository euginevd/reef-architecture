# Application

The main systems in each company, and the one way they may share data.

## 1. Application portfolio

Every main system, with who owns it, what it holds and where it is in its life. Each one has its own file, and [systems/](../systems/README.md) lists them with their owners, recovery tiers and plans.

| Company | Systems |
| --- | --- |
| Reef Bank | [Core banking](../systems/core-banking.md), [Payments and cards](../systems/payments.md), [Lending](../systems/lending.md), [Customer records](../systems/customer-records.md), [Financial crime systems](../systems/financial-crime.md), [Data warehouse](../systems/data-warehouse.md), [Digital banking](../systems/digital-banking.md), [aml-agents](../systems/aml-agents.md) |
| UnderCover | [Policy system](../systems/policy-system.md), [UnderCover website](../systems/undercover-website.md), [travel-claims](../systems/travel-claims.md) |
| Health Assist | [Member system](../systems/member-system.md), [Health claims system](../systems/health-claims.md), [Member app](../systems/member-app.md), [health-assist](../systems/health-assist.md) |
| Group | [arch-desk](../systems/arch-desk.md) |
| Every company | [Microsoft 365](../systems/microsoft-365.md), [ServiceNow](../systems/servicenow.md), [GitHub](../systems/github.md), [Contact centre](../systems/contact-centre.md), [Finance system](../systems/finance-system.md), [People system](../systems/people-system.md) |

Every app also has a record in ServiceNow ([STD-046.1](../standards/std-046-application-register.md)), and so does every AI agent ([STD-026.2](../standards/std-026-agent-ownership.md)).

- **Lifecycle:** blueprint, being built, in use, being retired or retired. A retired system stays on the list, so its code is never used again.
- **Cost and end of life:** each file has a yearly cost and the date its support or contract runs out. [Costs](costs.md) adds them up.
- **Shadow IT:** a tool or agent someone uses that isn’t on the list. It gets an owner and a record, or it’s switched off. Wiz will look for agents nobody registered, once it’s on.

### 1.1 System map

![Each company keeps its own systems, with one narrow path between two](images/systems.svg)

## 2. Sharing between companies

[PAT-001](../patterns/pat-001-interface.md) is the only way: share through one approved interface. Some data can never be shared at all ([STD-010.2](../standards/std-010-interfaces.md)).

### 2.1 Account check

The first interface that follows it is the [account check](../designs/account-check.md). It’s designed, and no repo has it yet.

## 3. Interfaces

The connections between systems that matter at group level. Inside one company, [PAT-002](../patterns/pat-002-integration.md) says whether to use an API, an event or a file. An interface inside one app stays in that app’s doc.

| ID | From | To | What moves | How | Status |
| --- | --- | --- | --- | --- | --- |
| <a id="int-01"></a>INT-01 | UnderCover | Reef Bank | The account check ([Account check](../designs/account-check.md)) | The platform’s hub and firewall | Designed |
| <a id="int-02"></a>INT-02 | aml-agents | Core banking, Customer records and Financial crime systems | Alerts, customers and transactions, read only. Drafts go back to the case | Private link, through the tool gateway | Stand-ins only |
| <a id="int-03"></a>INT-03 | travel-claims | Policy system | Policies and cover, read only | Private link, through the tool gateway | Stand-ins only |
| <a id="int-04"></a>INT-04 | travel-claims | The customer’s PayID | Payouts | Code only, never an agent | Simulated |
| <a id="int-05"></a>INT-05 | Reef Bank | The Australian Transaction Reports and Analysis Centre (AUSTRAC) | Suspicious matter reports | A person lodges each one | Outside the repos |
| <a id="int-06"></a>INT-06 | Every account on the platform | Microsoft Sentinel | Security logs | Built in from the first minute | Code only |
| <a id="int-07"></a>INT-07 | arch-desk | This repo | Principles, standards, patterns and systems, read only | From a copy of the repo | Out of date. It loaded the rules on 23 December 2026, before the 24 December rewrite |
| <a id="int-08"></a>INT-08 | health-assist | Member system and Health claims system | Cover and claims |  | Designed |
| <a id="int-09"></a>INT-09 | Reef Bank, both ways | Other banks | Name checks and reversals ([Scams](../designs/scams.md)) |  | Designed |
| <a id="int-10"></a>INT-10 | Reef Bank | Companies the Australian Competition and Consumer Commission (ACCC) has accredited | The data a customer agrees to share ([Open banking](../designs/sharing.md)) | One set of interfaces to the national standards, behind Cloudflare and the central edge | Designed |
| <a id="int-11"></a>INT-11 | UnderCover | Its underwriter | Policies sold, claims, claims too big to approve, and bad news ([UnderCover and its underwriter](../designs/underwriter.md)) | The platform’s hub and firewall | Designed |
| <a id="int-12"></a>INT-12 | Hospitals and Medicare, both ways | Health Assist | Cover checks, claims, payments and treatment data ([Hospitals and Medicare](../designs/hospitals.md)) | ECLIPSE, the hub Services Australia runs | Designed |
| <a id="int-13"></a>INT-13 | People system | SailPoint | Who joins, moves and leaves ([Back office](../designs/office.md)) |  | Designed |
| <a id="int-14"></a>INT-14 | Each company’s main systems | Finance system | Daily totals only, with no customer names | Overnight file | Designed |
| <a id="int-15"></a>INT-15 | Payments and cards | Core banking | Each payment, checked against the balance and posted to the account | API | Designed |
| <a id="int-16"></a>INT-16 | Payments and cards | Financial crime systems | Each payment, checked for scams before it goes | API to check, then an event once it’s sent | Designed |
| <a id="int-17"></a>INT-17 | Core banking, Lending and Customer records | The rest of the bank’s systems | What changed: an account, a loan or a customer’s details | Events | Designed |
| <a id="int-18"></a>INT-18 | Digital banking | Core banking, Lending, Customer records and Payments and cards | What a customer sees and asks for | APIs | Designed |
| <a id="int-19"></a>INT-19 | The bank’s main systems | Data warehouse, then the data platform | Copies for reports | Overnight file, with a count and a total | Designed |
| <a id="int-20"></a>INT-20 | UnderCover website | Policy system | Quotes, new policies and changes | API | Designed |
| <a id="int-21"></a>INT-21 | Member app | Member system and Health claims system | What a member sees and asks for | API | Designed |
| <a id="int-22"></a>INT-22 | Contact centre | Each company’s customer systems, kept apart | The record for the person on the phone, and what was agreed | API | Designed |
| <a id="int-23"></a>INT-23 | Lending | A credit bureau | A credit check, with the customer’s permission |  | Designed |
| <a id="int-24"></a>INT-24 | Payments and cards, both ways | The payment networks and the card processor | Payments in and out |  | Not checked |

A row marked “Designed” between systems that are in use says how it should work. Nobody has checked how it works today.

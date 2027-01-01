# Data

The group’s four data classes, who owns each kind of data and which system holds it. The policy behind it is [POL-004](../policies/pol-004-data-handling.md). Each app maps its own data to them in its own doc.

## 1. Classes

The class sets where data may live and who may see it.

| Class | Examples | Who may see it | Where it may live |
| --- | --- | --- | --- |
| Public | Published rates, product guides | Anyone, once approved for release | Any approved region: Sydney, Melbourne or Singapore |
| Internal | Policies, system telemetry with no customer data, the shared platform’s own designs, most code ([how to class a repo](coding-agents.md#class-of-each-repo)) | Staff only | Any approved region |
| Confidential | Strategy, internal financials, other system designs, staff data | Teams that need it | Sydney and Melbourne |
| Restricted | All customer data, claims, transactions, suspicious matter reports | Named roles, logged | Sydney and Melbourne |

Three markers narrow a class further: **tipping-off** for the bank’s suspicious matter data, **health** for medical details in travel and health claims, and **card** for the full card number, and the name and expiry date when they’re kept with it ([Card data](../designs/cards.md)).

**How it differs from government:** these are the group’s own classes, as is usual for a bank. Government uses OFFICIAL, OFFICIAL: Sensitive, PROTECTED, SECRET and TOP SECRET, and its Information Security Manual (ISM) sets controls by those. The two scales measure different things, so the group doesn’t match one to the other.

## 2. Retention

- **Security logs:** seven years in a locked archive. That’s the group’s own rule, chosen to match how long the bank keeps its money laundering records.
- **Business records:** the data owner decides, from the table, and the app deletes on time.

| Record | Kept for | Why |
| --- | --- | --- |
| Customer checks and money laundering records | 7 years after the customer leaves | AML/CTF Act |
| Loan assessments | 7 years from the loan’s start | A customer can ask for theirs until then ([Lending](../designs/lending.md)) |
| Scam decisions and policies | 6 years at least | [Scams](../designs/scams.md) |
| Open banking consents | 6 years | [Open banking](../designs/sharing.md) |
| Financial records | 7 years | Corporations Act, on [ASIC’s page](https://asic.gov.au/for-business-and-companies/companies/company-building-blocks/company-record-keeping/) |
| Staff time and pay records | 7 years | [Fair Work Ombudsman](https://www.fairwork.gov.au/pay-and-wages/paying-wages/record-keeping) |
| Travel policies and claims |  |  |
| Health claims and member records |  |  |
| Complaints |  |  |
| Call recordings |  |  |

A blank means nobody has settled it, and the privacy officer does by 30 June 2027 ([GEX-19](../risk/exceptions.md#gex-19)). A court case or an investigation stops the clock.

## 3. Loss prevention

Microsoft Purview labels documents and email with the same four classes. Once it’s switched on, it stops Restricted ones leaving by email, Teams, SharePoint or a laptop ([STD-006](../standards/std-006-data-loss.md)). It isn’t on yet ([GEX-09](../risk/exceptions.md#gex-09)).

## 4. AI data

Prompts, answers, agent memory, embeddings and evaluation sets are data like any other, so the same classes apply.

*An embedding is a list of numbers that stands for a piece of text, so an agent can search by meaning.*

The rules for AI data: its class ([STD-002.1](../standards/std-002-ai-class.md)), where it’s kept ([STD-001](../standards/std-001-residency.md)), how long for ([STD-007.1](../standards/std-007-data-retention.md)), agent memory ([STD-007.2](../standards/std-007-data-retention.md)) and evaluation sets ([STD-005](../standards/std-005-test-data.md)).

## 5. Data owners

Each data owner decides who may see their data, how long it’s kept (inside [section 2](#2-retention)) and whether it may be shared. The people who run the system look after it day to day, and can’t make those calls. 

| Data set | Company | Class | Data owner |
| --- | --- | --- | --- |
| Customers, accounts and transactions | Reef Bank | Restricted | The business head for that product |
| Alerts and suspicious matter reports | Reef Bank | Restricted, tipping-off | AML/CTF compliance officer |
| Customers, policies and claims | UnderCover | Restricted, with health for medical details | Head of claims operations |
| Policy wording and claims manual | UnderCover | Internal | Head of policy operations |
| Members, claims and invoices | Health Assist | Restricted, health | Head of member services, with the privacy officer for any new use |
| Security logs | Group | Restricted where they hold customer data, and Confidential once it’s masked | Chief information security officer |
| Staff records | Group | Confidential. Bank details, tax file numbers and background checks are Restricted | Head of people |

## 6. Data model

The main things the group keeps records about, and how they connect. Each solution’s doc has its own detail.

| Company | Record | Linked to |
| --- | --- | --- |
| Reef Bank | Customer | Their accounts, identity checks and risk rating |
| Reef Bank | Account | One or more customers, and its transactions |
| Reef Bank | Transaction | An account |
| Reef Bank | Alert | A customer, the transactions behind it and an analyst’s decision |
| Reef Bank | Suspicious matter report | One or more alerts |
| UnderCover | Policy | A customer, the people travelling and their cover |
| UnderCover | Claim | A policy, its documents, a decision and any payment |
| Health Assist | Member | Their cover, and the people on it |
| Health Assist | Claim | A member, an invoice, a decision and any benefit paid |
| Group | System | A company, an owner, a data class and a recovery tier |
| Group | AI agent | A system, an identity, a model and a risk rating |

**No shared customer record:** the same person can be a customer of all three companies, and nothing joins those records up. That’s on purpose, because the companies can’t see each other’s customers ([POL-009.5](../policies/pol-009-privacy.md)).

## 7. Data by system

Which system holds the master copy of each kind of data, and which ones only use it. The systems are in [Application 1](application.md#1-application-portfolio).

| System | Holds the master copy of | Uses |
| --- | --- | --- |
| Core banking | Accounts and their transactions: deposits, and loans once they’re paid out | Customers, by event. Payments, by API |
| Payments and cards | Payments, and card details | Balances, by API. Its own copy of customer details, kept current by event |
| Lending | Loan applications, assessments and contracts | Customers and accounts, by API |
| Customer records | Customers, identity checks and risk ratings | Risk ratings from Financial crime systems, by event |
| Financial crime systems | Alerts, case notes and decisions | Payments, by API before they go. Transactions and customers, by event |
| Data warehouse | Nothing. It holds copies, for reports | Overnight files from the bank’s main systems |
| aml-agents | Its findings and draft reports | Alerts, customers and transactions, read only |
| Policy system | Policies. Nobody has said what holds UnderCover’s customer records, and it’s due by 31 January 2027 |  |
| travel-claims | Travel claims, decisions and payouts, once it’s live. Nobody has said what holds them today, and it’s due by 31 January 2027 | Policies |
| Member system | Members and their cover |  |
| Health claims system | Claims, invoices and benefits | Members and cover. Hospital claims, through ECLIPSE ([Hospitals and Medicare](../designs/hospitals.md)) |
| health-assist |  | Members, cover and claims |
| Digital banking | Sign-in details, contact choices and activity records | Customers, accounts, loans and payments, by API |
| UnderCover website | Sign-in details, contact choices and activity records | Policies |
| Member app | Sign-in details, contact choices and activity records | Members, cover and claims |
| Contact centre | Its own activity records | Each company’s customers, kept apart |
| Finance system | The accounts, invoices and buying | Daily totals from each company’s main systems |
| People system | Staff records and payroll |  |
| arch-desk | Signed design reviews | This repo’s rules, read only |
| Microsoft 365 | Staff documents and email |  |
| ServiceNow | Records of systems, agents, changes and incidents |  |
| GitHub | Code, and the documents in these repos |  |

The bank’s rows follow [PAT-002](../patterns/pat-002-integration.md): an API when the answer is needed now, an event when something has happened, and a file overnight for reports. They’re a design, and today’s systems haven’t been checked against them. The connections are in [Application 3](application.md#3-interfaces). A blank means the system uses nobody else’s data.

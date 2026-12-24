# Data

The group’s four data classes, who owns each kind of data and which system holds it. The policy behind it is [POL-004](../policies/pol-004-data-handling.md). Each app maps its own data to them in its own doc.

## 1. Classes

The class sets where data may live and who may see it.

| Class | Examples | Who may see it | Where it may live |
| --- | --- | --- | --- |
| Public | Published rates, product guides | Anyone, once approved for release | Any approved region |
| Internal | Policies, system telemetry with no customer data, the shared platform’s own designs | Staff only | Any approved region |
| Confidential | Strategy, internal financials, other system designs, staff data | Teams that need it | Sydney and Melbourne |
| Restricted | All customer data, claims, transactions, suspicious matter reports | Named roles, logged | Sydney and Melbourne |

Three markers narrow a class further: **tipping-off** for the bank’s suspicious matter data, **health** for medical details in travel and health claims, and **card** for the full card number, and the name and expiry date when they’re kept with it ([Card data](../designs/cards.md)).

**How it differs from government:** these are the group’s own classes, as is usual for a bank. Government uses OFFICIAL, OFFICIAL: Sensitive, PROTECTED, SECRET and TOP SECRET, and its Information Security Manual (ISM) sets controls by those. The two scales measure different things, so the group doesn’t match one to the other.

## 2. Retention

- **Security logs:** seven years in a locked archive. That’s the group’s own rule, chosen to match how long the bank keeps its money laundering records.
- **Business records:** each app sets its own.

## 3. Loss prevention

Microsoft Purview labels documents and email with the same four classes. It stops Restricted ones leaving by email, Teams, SharePoint or a laptop ([STD-006](../standards/std-006-data-loss.md)).

## 4. AI data

Prompts, answers, agent memory, embeddings and evaluation sets are data like any other, so the same classes apply.

*An embedding is a list of numbers that stands for a piece of text, so an agent can search by meaning.*

The rules for AI data are in [Standards 1](standards.md#standards-1): its class ([STD-002](../standards/std-002-ai-class.md)), where it’s kept ([STD-001](../standards/std-001-residency.md)), how long for ([STD-007](../standards/std-007-data-retention.md)), agent memory ([STD-008](../standards/std-008-agent-memory.md)) and evaluation sets ([STD-005](../standards/std-005-test-data.md)).

## 5. Data owners

Each data owner decides who may see their data, how long it’s kept and whether it may be shared. The people who run the system look after it day to day, and can’t make those calls. The roles are proposed, apart from UnderCover’s policy wording, which data governance already owns.

| Data set | Company | Class | Data owner |
| --- | --- | --- | --- |
| Customers, accounts and transactions | Reef Bank | Restricted | The business head for that product |
| Alerts and suspicious matter reports | Reef Bank | Restricted, tipping-off | AML/CTF compliance officer |
| Customers, policies and claims | UnderCover | Restricted, with health for medical details | Head of claims operations |
| Policy wording and claims manual | UnderCover | Internal | Data governance |
| Members, claims and invoices | Health Assist | Restricted, health | Head of member services, with the privacy officer for any new use |
| Security logs | Group | Restricted where they hold customer data | Chief information security officer |
| Staff records | Group | Confidential | Head of people |

## 6. Data model

The main things the group keeps records about, and how they connect. It’s *proposed*, and each solution’s doc has its own detail.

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

Which system holds the master copy of each kind of data, and which ones only use it. It’s *proposed*. The systems are in [Application 1](application.md#1-application-portfolio).

| System | Holds the master copy of | Uses |
| --- | --- | --- |
| Core banking | Accounts, deposits and their transactions |  |
| Payments and cards | Payments, and card details |  |
| Lending | Loans |  |
| Customer records | Customers, identity checks and risk ratings |  |
| Financial crime systems | Alerts, case notes and decisions | Transactions and customers |
| Data warehouse | Nothing. It holds copies, for reports |  |
| aml-agents | Its findings and draft reports | Alerts, customers and transactions, read only |
| Policy system | Policies |  |
| travel-claims | Travel claims, decisions and payouts | Policies |
| Member system | Members and their cover |  |
| Health claims system | Claims, invoices and benefits |  |
| health-assist |  | Members, cover and claims |
| Digital banking | Sign-in details, contact choices and activity records | Customers, accounts and payments |
| UnderCover website | Sign-in details, contact choices and activity records | Policies |
| Member app | Sign-in details, contact choices and activity records | Members, cover and claims |
| Contact centre | Its own activity records | Each company’s customers, kept apart |
| Finance system | The accounts, invoices and buying | Daily totals from each company’s main systems |
| People system | Staff records and payroll |  |
| arch-desk | Signed design reviews | This repo’s rules, read only |
| Microsoft 365 | Staff documents and email |  |
| ServiceNow | Records of systems, agents, changes and incidents |  |
| GitHub | Code, and the documents in these repos |  |

The blanks are real gaps. Nobody has settled what the bank’s own systems share with each other.

# Data

The group’s four data classes, and the rules that hold for data in every company. Each app maps its own data to them in its own doc.

## 1. Classes

The class sets where data may live and who may see it.

| Class | Examples | Who may see it | Where it may live |
| --- | --- | --- | --- |
| Public | Published rates, product guides | Anyone, once approved for release | Any approved region |
| Internal | Policies, system telemetry with no customer data | Staff only | Any approved region |
| Confidential | Strategy, internal financials, system designs, staff data | Teams that need it | Sydney and Melbourne |
| Restricted | All customer data, claims, transactions, suspicious matter reports | Named roles, logged | Sydney and Melbourne |

Two markers narrow a class further: **tipping-off** for the bank’s suspicious matter data, and **health** for medical details in travel and health claims.

**How it differs from government:** these are the group’s own classes, as is usual for a bank. Government uses OFFICIAL, OFFICIAL: Sensitive, PROTECTED, SECRET and TOP SECRET, and its Information Security Manual (ISM) sets controls by those. The two scales measure different things, so the group doesn’t match one to the other.

## 2. Retention

- **Security logs:** seven years in a locked archive. That’s the group’s own rule, chosen to match how long the bank keeps its money laundering records.
- **Business records:** each app sets its own.

## 3. Loss prevention

Microsoft Purview labels documents and email with the same four classes. It stops Restricted ones leaving by email, Teams, SharePoint or a laptop ([STD-006](../standards/std-006-labelled-and-kept-in.md)).

## 4. AI data

Prompts, answers, agent memory, embeddings and evaluation sets are data like any other, so the same classes apply.

*An embedding is a list of numbers that stands for a piece of text, so an agent can search by meaning.*

The rules for AI data are in [Standards 1](../README.md#standards-1): its class ([STD-002](../standards/std-002-ai-data-keeps-its-class.md)), where it’s kept ([STD-001](../standards/std-001-customer-data-stays-in-australia.md)), how long for ([STD-007](../standards/std-007-kept-for-a-set-time.md)), agent memory ([STD-008](../standards/std-008-short-agent-memory.md)) and evaluation sets ([STD-005](../standards/std-005-no-real-data-in-testing.md)).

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

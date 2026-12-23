# Application

The main systems in each company, and the one way they may share data.

## 1. Application portfolio

Every main system, with who owns it, what it holds and where it is in its life. Each one has its own file in systems/. The owners and recovery tiers are *proposed*, except for aml-agents, travel-claims and health-assist, which their own docs set. A blank there means nobody has settled it yet.

| Company | Systems |
| --- | --- |
| Reef Bank | [Core banking](../systems/core-banking.md), [Payments and cards](../systems/payments-and-cards.md), [Lending](../systems/lending.md), [Customer records](../systems/customer-records.md), [Financial crime systems](../systems/financial-crime-systems.md), [Data warehouse](../systems/data-warehouse.md), [aml-agents](../systems/aml-agents.md) |
| UnderCover | [Policy system](../systems/policy-system.md), [travel-claims](../systems/travel-claims.md) |
| Health Assist | [health-assist](../systems/health-assist.md) |
| Group | [arch-desk](../systems/arch-desk.md) |
| Every company | [Microsoft 365](../systems/microsoft-365.md), [ServiceNow](../systems/servicenow.md), [GitHub](../systems/github.md) |

Every app also has a record in ServiceNow ([STD-046](../standards/std-046-application-register.md)), and so does every AI agent ([STD-027](../standards/std-027-agent-inventory.md)).

- **Lifecycle:** blueprint, being built, in use, being retired or retired. A retired system stays on the list, so its code is never used again.
- **Shadow IT:** a tool or agent someone uses that isn’t on the list. It gets an owner and a record, or it’s switched off. Wiz already looks for agents nobody registered.

### 1.1 System map

![Each company keeps its own systems, with one narrow path between two](images/systems-and-data.svg)

## 2. Sharing between companies

This is the group’s first pattern: [PAT-001](../patterns/pat-001-share-through-one-approved-interface.md), Share through one approved interface. It’s a must, owned by the chief information security officer (*proposed*, like its ID and examples). Some data can never be shared at all ([STD-011](../standards/std-011-prohibited-data-sharing.md)).

### 2.1 Account check

The first interface that follows it is the [account check](../reference/account-check.md). It’s designed, and no repo has it yet.

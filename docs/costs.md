# Costs and dates

Every cost here is made up, for a made-up group, and so are the dates apart from those in [3.1](#31-published-dates). This page adds up what each system costs a year, and says where the published end-of-life dates come from. 

## 1. Totals

Each system’s own page in [systems/](../systems) holds its figure. The check adds them up and compares them with this table.

| Company | A year |
| --- | --- |
| Reef Bank | A$81,194,400 |
| UnderCover | A$3,384,000 |
| Health Assist | A$8,000,000 |
| Shared by the group | A$23,060,000 |
| **Total** | **A$115,638,400** |

- **Counted:** licences, subscriptions, support, hosting and running costs.
- **Left out:** staff, projects and the [shared platforms](../platforms), so this isn’t everything the group spends on technology.
- **Blank:** health-assist, because it has no business case or accounts yet.
- **Is it realistic?** An Australian bank about the size of Reef Bank reported a bit under A$75 million of technology costs for one half-year, before staff. That’s close to A$150 million a year. Reef Bank’s A$81 million for its own systems fits under it, with room for its share of everything else.
- **Against the limits in [Approvals](approvals.md):** arch-desk’s cost alone puts it on the middle path, and the whole group relying on it moves it up to the full one. Cost puts aml-agents and travel-claims on the middle path over three years, and customer data moves them up too. Everything else is past A$1 million, so it takes the full one.

## 2. What each cost pays for

| System | What it pays for | On its end-of-life date |
| --- | --- | --- |
| [Core banking](../systems/core-banking.md) | Licence, support, and its share of the data centres | Support ends |
| [Payments and cards](../systems/payments.md) | Licence and support, the card processor and payment network fees | Support ends |
| [Digital banking](../systems/digital-banking.md) | Licence and support for the app and website | Support ends |
| [Lending](../systems/lending.md) | Licence and support | Support ends |
| [Financial crime systems](../systems/financial-crime.md) | Licences, and the lists they screen against | Support ends |
| [Data warehouse](../systems/data-warehouse.md) | Licence, storage and support | Support ends |
| [Customer records](../systems/customer-records.md) | Licence and support | Support ends |
| [aml-agents](../systems/aml-agents.md) | Its three account budgets, from [its request in landing-zones](https://github.com/euginevd/landing-zones/blob/main/requests/teams/amla.yaml) | Its AI model could end |
| [Policy system](../systems/policy-system.md) | Licence and support | Support ends |
| [UnderCover website](../systems/undercover-website.md) | Licence, hosting and support | Support ends |
| [travel-claims](../systems/travel-claims.md) | Its three account budgets, from [its request in landing-zones](https://github.com/euginevd/landing-zones/blob/main/requests/teams/tcla.yaml) | Its AI model could end |
| [Health claims system](../systems/health-claims.md) | Subscription, and the link to hospitals and Medicare | The contract ends |
| [Member system](../systems/member-system.md) | Subscription | The contract ends |
| [Member app](../systems/member-app.md) | Subscription | The contract ends |
| [Microsoft 365](../systems/microsoft-365.md) | Licences for about 5,000 staff, which is a guess for the whole group | The contract ends |
| [Contact centre](../systems/contact-centre.md) | Subscription and call charges | The contract ends |
| [Finance system](../systems/finance-system.md) | Subscription | The contract ends |
| [ServiceNow](../systems/servicenow.md) | Subscription | The contract ends |
| [People system](../systems/people-system.md) | Subscription, payroll included | The contract ends |
| [GitHub](../systems/github.md) | Licences for about 500 people who write code, with Advanced Security and Copilot | The contract ends |
| [arch-desk](../systems/arch-desk.md) | Hosting and AI model use | Its AI model could end |

## 3. End-of-life dates

Each system’s page has its date, and the table above says what happens on it. A made-up date falls on the last day of its month.

- **The main systems name no product,** so their dates can’t come from a maker. They’re made up, and so are the contract dates.
- **The data warehouse is the first big one to go,** on purpose. Its date is 18 months away, so a planner has something to find.
- **Bought as a service:** no end-of-support date was found for Microsoft 365, ServiceNow or GitHub, so they use the end of the contract. Microsoft [promises 12 months’ notice](https://learn.microsoft.com/lifecycle/policies/modern) if it ends something with nothing to replace it.

### 3.1 Published dates

Read on 24 December 2026:

| What | Used by | Date | What it means |
| --- | --- | --- | --- |
| [Claude Opus 5.5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html) on AWS | aml-agents, travel-claims | 22 September 2027 | The earliest it could end. AWS gives six months’ notice |
| [Claude Sonnet 5.5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-5.html) on AWS | aml-agents, travel-claims | 28 September 2027 | The same |
| [Claude Haiku 5.5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html) on AWS | aml-agents, travel-claims, arch-desk | 7 October 2027 | The same |
| [Debian 13](https://www.debian.org/releases/trixie/), under its agents | aml-agents | 9 August 2028 | Normal support ends. A long-term support team carries on until 30 June 2030 |
| [Python 3.12](https://devguide.python.org/versions/) | aml-agents | October 2028 | No more security fixes. AWS also [stops supporting it on Lambda](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html) on 31 October 2028 |
| [Python 3.14](https://devguide.python.org/versions/) | travel-claims | October 2030 | No more security fixes |

The system page carries the first date that would stop it working, which is the model’s.

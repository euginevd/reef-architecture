# Systems

Everything the group runs, who owns it and when it needs replacing.

![A system has an owner from its first day to its last](../docs/images/system-loop.svg)

| Company | System | Owner | Recovery tier | End of life | Plan |
| --- | --- | --- | --- | --- | --- |
| Reef Bank | [Core banking](core-banking.md) | Head of banking operations | Critical | 2031-06-30 | Replace |
|  | [Payments and cards](payments.md) | Head of payments | Critical | 2029-12-31 | Replace |
|  | [Digital banking](digital-banking.md) | Head of customer operations | Critical | 2030-12-31 | Keep |
|  | [Lending](lending.md) | Head of lending | Important | 2030-06-30 | Keep |
|  | [Customer records](customer-records.md) | Head of customer operations | Important | 2030-06-30 | Keep |
|  | [Financial crime systems](financial-crime.md) | Head of financial crime | Critical | 2029-06-30 | Keep |
|  | [Data warehouse](data-warehouse.md) | Head of data | Standard | 2028-06-30 | Replace |
|  | [aml-agents](aml-agents.md) | Head of financial crime | Important | 2027-09-22 | Keep |
| UnderCover | [Policy system](policy-system.md) | Head of policy operations | Important | 2029-12-31 | Keep |
|  | [UnderCover website](undercover-website.md) | Head of policy operations | Important | 2030-06-30 | Keep |
|  | [travel-claims](travel-claims.md) | Head of claims operations | Important | 2027-09-22 | Keep |
| Health Assist | [Member app](member-app.md) | Head of member services | Important | 2028-12-31 | Keep |
|  | [Member system](member-system.md) | Head of member services | Important | 2029-06-30 | Keep |
|  | [Health claims system](health-claims.md) | Head of health claims | Important | 2029-06-30 | Keep |
|  | [health-assist](health-assist.md) | Head of member services | Important |  | Keep |
| Every company | [GitHub](github.md) | Head of cloud | Important | 2027-12-31 | Keep |
|  | [Microsoft 365](microsoft-365.md) | Chief information officer | Important | 2028-06-30 | Keep |
|  | [ServiceNow](servicenow.md) | Chief information officer | Important | 2028-12-31 | Keep |
|  | [Contact centre](contact-centre.md) | Chief information officer | Important | 2029-12-31 | Keep |
|  | [Finance system](finance-system.md) | Head of finance | Important | 2030-06-30 | Keep |
|  | [People system](people-system.md) | Head of people | Important | 2029-12-31 | Keep |
| Group | [arch-desk](arch-desk.md) | Enterprise architect | Standard | 2027-09-28 | Keep |

- **Plan:** keep, replace or retire. Three are being replaced: core banking, payments and the data warehouse ([Roadmap 2](../docs/roadmap.md#2-steps)).
- **End of life:** the first day its support, contract or AI model could end. Most are made up, and [Costs 3](../docs/costs.md#3-end-of-life-dates) says which. Keeping a system still means renewing it before that day.
- **Payments:** its support ends in 2029. The head of payments recommends what comes next by 30 June 2027 ([the design](../designs/payments.md)), and until it’s replaced it stays put ([DEC-30](../decisions/dec-30-own-centres.md)).
- **Blank:** health-assist, because it has no business case yet.

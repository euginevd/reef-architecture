# Risk register

## 4. Risks

The group’s risk register. Seven are Too high today, so they come first: customer data, service outages, third parties, model risk, a missed obligation, financial crime and cyber attack. Each has one owner in the first line for the group’s view. Each company’s chief executive owns their own company’s share, and the chief risk officer’s team challenges the rating. “Likely” means it could happen within a year, and the level already counts that. The residual level counts only once the controls are proven live. Until then “Today” is the inherent level, or Too high if the risk’s own limit in [Risk 2](appetite.md#2-appetite) is broken. All eleven were rated on 24 December 2026, and are rated again every year or when something changes.

| ID | Risk | Owner | Today | Residual |
| --- | --- | --- | --- | --- |
| <a id="risk-01"></a>RISK-01 | **Customer data** is stolen, leaked or mixed between companies | Chief information security officer (CISO) | Too high | Medium |
| <a id="risk-02"></a>RISK-02 | **Service outages:** payments or claims are down for longer than their limit | Chief information officer | Too high | Medium |
| <a id="risk-03"></a>RISK-03 | **Third parties:** a material service provider, meaning a supplier that a critical operation relies on, fails or changes its terms | Chief information officer | Too high | Medium |
| <a id="risk-04"></a>RISK-04 | **Contagion:** a problem in one company spreads to another | Group chief executive | High | Medium |
| <a id="risk-05"></a>RISK-05 | **Model risk:** a model, AI included, gives wrong answers that people rely on | Chief information officer | Too high | Medium |
| <a id="risk-06"></a>RISK-06 | **Missed obligation:** a duty to a regulator is missed, or can’t be proved | Group chief executive | Too high | Medium |
| <a id="risk-07"></a>RISK-07 | **Financial crime:** the bank is used to launder money, or a customer is scammed, and nobody catches it | Reef Bank’s chief executive | Too high | High |
| <a id="risk-08"></a>RISK-08 | **Unfair treatment:** customers get a wrong or biased decision | Group chief executive | High | Medium |
| <a id="risk-09"></a>RISK-09 | **Cyber attack:** ransomware or something like it takes critical services down | CISO | Too high | High, until recovery from an attack fits inside four hours or the boards set a limit for one |
| <a id="risk-10"></a>RISK-10 | **Ageing systems:** core banking, payments or the data warehouse runs past its vendor’s support | Reef Bank’s chief executive | High | Medium |
| <a id="risk-11"></a>RISK-11 | **Fraud:** someone makes a false claim or a payment the customer didn’t agree to, or staff steal or take a bribe | Group chief executive | High | Medium |

<details>
<summary><b>Controls, requirements and who’s accepted each one</b></summary>

| Risk | Inherent | Main controls | Requirements | Accepted by, and until |
| --- | --- | --- | --- | --- |
| [RISK-01](#risk-01) | Too high, likely | Separate accounts and keys, the data perimeter, and Restricted data kept in Australia | [REQ-01](../docs/requirements.md#req-01) to [REQ-03](../docs/requirements.md#req-03) |  |
| [RISK-02](#risk-02) | Too high, likely | Recovery tiers, a second region, and work by hand until systems are back | [REQ-04](../docs/requirements.md#req-04) |  |
| [RISK-03](#risk-03) | High | A tested exit plan, and only approved services | [REQ-05](../docs/requirements.md#req-05) |  |
| [RISK-04](#risk-04) | High | One company’s keys and network can be cut off alone | [REQ-06](../docs/requirements.md#req-06) |  |
| [RISK-05](#risk-05) | High, likely | Approved models, a person deciding anything material, and a kill switch | [REQ-07](../docs/requirements.md#req-07), [REQ-08](../docs/requirements.md#req-08) |  |
| [RISK-06](#risk-06) | High, likely | The obligations map and deadlines ([Compliance 2](../compliance/obligations.md#2-obligations) and [3](../compliance/deadlines.md#3-deadlines)), change records and locked logs | [REQ-09](../docs/requirements.md#req-09), [REQ-10](../docs/requirements.md#req-10) |  |
| [RISK-07](#risk-07) | Too high, likely | Today’s [financial crime systems](../systems/financial-crime.md), and analysts who look at every alert. aml-agents and the [scams design](../designs/scams.md) add to them, and neither is live | None of the 11. It’s the bank’s own, in [OBL-14](../compliance/obligations.md#obl-14) and [OBL-17](../compliance/obligations.md#obl-17) |  |
| [RISK-08](#risk-08) | High, likely | A person on every declined claim ([STD-028](../standards/std-028-human-oversight.md)), and fairness tests ([STD-031.2](../standards/std-031-agent-evaluation.md)) | [REQ-07](../docs/requirements.md#req-07) |  |
| [RISK-09](#risk-09) | Too high, likely | Passkeys, separate networks, alerts watched, holes fixed on time ([STD-049](../standards/std-049-vulnerability-management.md)), and locked backups restored in a clean account ([STD-041](../standards/std-041-immutable-backups.md)) | [REQ-03](../docs/requirements.md#req-03), [REQ-04](../docs/requirements.md#req-04), [REQ-10](../docs/requirements.md#req-10) |  |
| [RISK-10](#risk-10) | High | Replacements on the [roadmap](../docs/roadmap.md#2-steps) before each date ([DEC-27](../decisions/dec-27-core-banking.md), [DEC-28](../decisions/dec-28-data-warehouse.md)), and a switch-off date for the old ones ([STD-052](../standards/std-052-switch-off.md)) | [REQ-04](../docs/requirements.md#req-04) |  |
| [RISK-11](#risk-11) | High, likely | Two people for every payment and change of bank details ([POL-003.4](../policies/pol-003-access-control.md)), a person on every large or doubtful claim, and conflicts of interest declared ([POL-011](../policies/pol-011-financial-crime.md)) | None of the 11. It’s in [POL-011](../policies/pol-011-financial-crime.md) |  |

</details>

Nobody has accepted any of these, so that column is blank. RISK-07 and RISK-10 are Reef Bank’s alone, and the rest touch all three companies.

**The seven that are Too high:** nobody below a board can accept one, so each has a fix. [Risk on a page](posture.md) has its evidence, gap and dates.

**Left out:** credit, market, liquidity and insurance risk. A real group has them, and CPS 220 asks for them, but finance and actuaries own them and they don’t shape a design.

# Risk register

## 4. Risks

The group’s risk register. The top five are the ones that are Too high today: customer data, third parties, model risk, financial crime and cyber attack. Each has one owner in the first line for the group’s view. Each company’s chief executive owns their own company’s share, and the chief risk officer’s team challenges the rating. The residual level counts only once the controls are proven live. Until then “Today” is the inherent level, or Too high if a limit in [Risk 2](appetite.md#2-appetite) is broken. All ten were rated on 24 December 2026, and are rated again every year or when something changes.

| ID | Risk | Owner | Inherent | Main controls | Today | Residual | Requirements | Accepted by, and until |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="risk-01"></a>RISK-01 | **Customer data** is stolen, leaked or mixed between companies | Chief information security officer (CISO) | Too high | Separate accounts and keys, the data perimeter, and Restricted data kept in Australia | Too high | Medium | [REQ-01](../docs/requirements.md#req-01) to [REQ-03](../docs/requirements.md#req-03) |  |
| <a id="risk-02"></a>RISK-02 | **Service outages:** payments or claims are down for longer than their limit | Chief information officer | High | Recovery tiers, a second region, and work by hand until systems are back | High | Medium | [REQ-04](../docs/requirements.md#req-04) |  |
| <a id="risk-03"></a>RISK-03 | **Third parties:** a material service provider, meaning a supplier that a critical operation relies on, fails or changes its terms | Chief information officer | High | A tested exit plan, and only approved services | Too high | Medium | [REQ-05](../docs/requirements.md#req-05) |  |
| <a id="risk-04"></a>RISK-04 | **Contagion:** a problem in one company spreads to another | Group chief executive | High | One company’s keys and network can be cut off alone | High | Low | [REQ-06](../docs/requirements.md#req-06) |  |
| <a id="risk-05"></a>RISK-05 | **Model risk:** a model, AI included, gives wrong answers that people rely on | Chief information officer | High | Approved models, a person deciding anything material, and a kill switch | Too high | Medium | [REQ-07](../docs/requirements.md#req-07), [REQ-08](../docs/requirements.md#req-08) |  |
| <a id="risk-06"></a>RISK-06 | **Missed obligation:** a duty to a regulator is missed, or can’t be proved | Group chief executive | High | The obligations map and deadlines ([Compliance 2](../compliance/obligations.md#2-obligations) and [3](../compliance/deadlines.md#3-deadlines)), change records and locked logs | High | Medium | [REQ-09](../docs/requirements.md#req-09), [REQ-10](../docs/requirements.md#req-10) |  |
| <a id="risk-07"></a>RISK-07 | **Financial crime:** the bank is used to launder money, or a customer is scammed, and nobody catches it | Reef Bank’s chief executive | Too high | Today’s [financial crime systems](../systems/financial-crime.md), and analysts who look at every alert. aml-agents and the [scams design](../designs/scams.md) add to them, and neither is live | Too high | Too high | None of the 11. It’s the bank’s own, in [OBL-14](../compliance/obligations.md#obl-14) and [OBL-17](../compliance/obligations.md#obl-17) |  |
| <a id="risk-08"></a>RISK-08 | **Unfair treatment:** customers get a wrong or biased decision | Group chief executive | High | A person on every declined claim ([STD-028](../standards/std-028-human-oversight.md)), and fairness tests ([STD-031.2](../standards/std-031-agent-evaluation.md)) | High | Medium | [REQ-07](../docs/requirements.md#req-07) |  |
| <a id="risk-09"></a>RISK-09 | **Cyber attack:** ransomware or something like it takes critical services down | CISO | Too high | Passkeys, separate networks, alerts watched, holes fixed on time ([STD-049](../standards/std-049-vulnerability-management.md)), and locked backups restored in a clean account ([STD-041](../standards/std-041-immutable-backups.md)) | Too high | Medium | [REQ-03](../docs/requirements.md#req-03), [REQ-04](../docs/requirements.md#req-04), [REQ-10](../docs/requirements.md#req-10) |  |
| <a id="risk-10"></a>RISK-10 | **Ageing systems:** core banking, payments or the data warehouse runs past its vendor’s support | Reef Bank’s chief executive | High | Replacements on the [roadmap](../docs/roadmap.md#2-steps) before each date ([DEC-27](../decisions/dec-27-core-banking.md), [DEC-28](../decisions/dec-28-data-warehouse.md)), and a switch-off date for the old ones ([STD-052](../standards/std-052-switch-off.md)) | High | Medium | [REQ-04](../docs/requirements.md#req-04) |  |

Nobody has accepted any of these, so the last column is blank.

**Five are Too high today.** Nobody can accept a risk at that level, so each has a fix under way or it goes to the group board:

| Risk | What isn’t there yet | What brings it down, and by when |
| --- | --- | --- |
| [RISK-01](#risk-01) | Proof that live systems keep data in Australia and companies apart. Nothing stops a Restricted file leaving ([GEX-09](exceptions.md#gex-09)) | The [live system checks](../compliance/baseline.md), from February to September 2027 |
| [RISK-03](#risk-03) | Any supplier assessed, or any exit plan tested ([GEX-06](exceptions.md#gex-06)) | The first five suppliers by 31 March 2027, the rest by 30 September, and one exit rehearsed |
| [RISK-05](#risk-05) | Any AI model or system rated, with two coding agents already in use ([GEX-12](exceptions.md#gex-12)) | The model risk committee’s first meeting, by 28 February 2027 |
| [RISK-07](#risk-07) | The scam controls, and the bank’s written money laundering program | The [scams design](../designs/scams.md) by 1 July 2027, and the program by 31 March. It stays Too high until both are working |
| [RISK-09](#risk-09) | Anyone watching at night, managed laptops ([GEX-08](exceptions.md#gex-08)) and clean servers to recover on. Without those servers, core banking and payments could be down for days, and their limit is four hours | On call from January 2027, a provider picked by 31 March, clean servers by 30 September, and laptops once they’re funded |

The dates are from [the 2027 plan](../compliance/plan.md).

**Left out:** credit, market, liquidity and insurance risk. A real group has them, and CPS 220 asks for them, but finance and actuaries own them and they don’t shape a design.

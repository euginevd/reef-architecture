# Risk register

## 4. Risks

The group’s risk register. The first five, with cyber attack and ageing systems, are the group’s top risks. The residual level counts only once the controls are proven live, so until then each risk is treated as if it’s still at its inherent level.

| ID | Risk | Owner | Inherent | Main controls | Residual | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="risk-01"></a>RISK-01 | **Customer data** is stolen, leaked or mixed between companies | Chief information security officer (CISO) | Too high | Separate accounts and keys, the data perimeter, and Restricted data kept in Australia | Medium | [REQ-01](../docs/requirements.md#req-01) to [REQ-03](../docs/requirements.md#req-03) |
| <a id="risk-02"></a>RISK-02 | **Service outages:** payments or claims are down for longer than their limit | Each company’s chief executive | High | Recovery tiers, a second region, and work by hand until systems are back | Medium | [REQ-04](../docs/requirements.md#req-04) |
| <a id="risk-03"></a>RISK-03 | **Third parties:** a material service provider, meaning a supplier that a critical operation relies on, fails or changes its terms | Chief risk officer | High | A tested exit plan, and only approved services | Medium | [REQ-05](../docs/requirements.md#req-05) |
| <a id="risk-04"></a>RISK-04 | **Contagion:** a problem in one company spreads to another | Group chief executive | High | One company’s keys and network can be cut off alone | Low | [REQ-06](../docs/requirements.md#req-06) |
| <a id="risk-05"></a>RISK-05 | **Model risk:** a model, AI included, gives wrong answers that people rely on | Chief risk officer | High | Approved models, a person deciding anything material, and a kill switch | Medium | [REQ-07](../docs/requirements.md#req-07), [REQ-08](../docs/requirements.md#req-08) |
| <a id="risk-06"></a>RISK-06 | **Missed obligation:** a duty to a regulator is missed, or can’t be proved | Chief risk officer | High | The obligations map and deadlines ([Compliance 2](../compliance/obligations.md#2-obligations) and [3](../compliance/deadlines.md#3-deadlines)), change records and locked logs | Medium | [REQ-09](../docs/requirements.md#req-09), [REQ-10](../docs/requirements.md#req-10) |
| <a id="risk-07"></a>RISK-07 | **Financial crime:** the bank is used to launder money, or a customer is scammed, and nobody catches it | Reef Bank’s chief executive | Too high | aml-agents for alerts. Scams have a [design](../designs/scams.md), and nothing is built yet | High | None |
| <a id="risk-08"></a>RISK-08 | **Unfair treatment:** customers get a wrong or biased decision | Each company’s chief executive | High | A person on every declined claim ([STD-028](../standards/std-028-human-oversight.md)), and fairness tests ([STD-031.2](../standards/std-031-agent-evaluation.md)) | Medium | [REQ-07](../docs/requirements.md#req-07) |
| <a id="risk-09"></a>RISK-09 | **Cyber attack:** ransomware or something like it takes critical services down | CISO | Too high | Passkeys and managed devices, separate networks, alerts watched day and night, holes fixed on time ([STD-049](../standards/std-049-vulnerability-management.md)), and locked backups restored in a clean account ([STD-041](../standards/std-041-immutable-backups.md)) | Medium | [REQ-03](../docs/requirements.md#req-03), [REQ-04](../docs/requirements.md#req-04), [REQ-10](../docs/requirements.md#req-10) |
| <a id="risk-10"></a>RISK-10 | **Ageing systems:** core banking or the data warehouse runs past its vendor’s support | Reef Bank’s chief executive | High | Replacements on the [roadmap](../docs/roadmap.md#2-steps) before each date ([DEC-27](../decisions/dec-27-core-banking.md), [DEC-28](../decisions/dec-28-data-warehouse.md)), and a switch-off date for the old ones ([STD-052](../standards/std-052-switch-off.md)) | Medium | [REQ-04](../docs/requirements.md#req-04) |

Financial crime stays High until the scam controls are built, which is above the group’s very low appetite for it ([Risk 2](appetite.md#2-appetite)).

**Left out:** credit, market, liquidity and insurance risk. A real group has them, and CPS 220 asks for them, but finance and actuaries own them and they don’t shape a design.

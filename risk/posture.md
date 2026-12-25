# Risk on a page

The risks that are Too high today, and what closes each one. The levels, owners and other risks are in [the register](risks.md#4-risks), and the dates come from [the 2027 plan](../compliance/plan.md). Nothing is proven in a real cloud yet, and no board has approved any of this.

| Risk | Main control | Evidence | Gap | What closes it |
| --- | --- | --- | --- | --- |
| **Customer data** ([RISK-01](risks.md#risk-01)) | Separate accounts and keys, the data perimeter, and Restricted data kept in Australia | Tested with mocks | No proof that live systems do this. Nothing stops a Restricted file leaving ([GEX-09](exceptions.md#gex-09)) | **28 February:** first [live system checks](../compliance/baseline.md)<br>**30 September:** the rest, and Restricted files blocked |
| **Service outages** ([RISK-02](risks.md#risk-02)) | Recovery tiers, a second region, and work by hand | Tested with mocks for the settings, designed for the recovery time | No recovery test, and no continuity plan ([GEX-17](exceptions.md#gex-17)) | **31 March:** a plan for each company<br>**30 June:** payments and core banking tested<br>**30 September:** the rest tested |
| **Third parties** ([RISK-03](risks.md#risk-03)) | A tested exit plan, and only approved services | Tested with mocks, for the plan on a request | No supplier assessed, and no exit plan tested ([GEX-06](exceptions.md#gex-06)) | **31 March:** first six assessed<br>**30 September:** the rest, and one exit rehearsed<br>**23 December:** an exit for each other Critical operation |
| **Model risk** ([RISK-05](risks.md#risk-05)) | Approved models, a person deciding, and a kill switch | Tested with mocks for the models and kill switch, up to each app for the person | No model or system rated, with two coding agents in use ([GEX-12](exceptions.md#gex-12)) | **28 February:** the suppliers of the allowed models checked<br>**30 June:** both coding agents rated |
| **Missed obligation** ([RISK-06](risks.md#risk-06)) | The obligations map and deadlines, change records and locked logs | Tested with mocks, for change records and logs | No lawyer has said which gaps are real | **31 January:** a lawyer’s advice, and whether a regulator has to be told |
| **Financial crime** ([RISK-07](risks.md#risk-07)) | Today’s systems, and analysts who look at every alert | Designed, for the scam controls | No scam controls, and no written money laundering program | **31 March:** the program written<br>**1 July:** the [scam controls](../designs/scams.md) live |
| **Cyber attack** ([RISK-09](risks.md#risk-09)) | Passkeys, separate networks, watched alerts and locked backups | Tested with mocks for access and logs, designed for recovery | Nobody watching at night, no managed laptops ([GEX-08](exceptions.md#gex-08)), and no clean servers to recover on | **31 January:** someone on call<br>**30 September:** clean servers<br>**30 November:** every laptop managed |

All dates are in 2027. Two risks need more than the dates:

- **Financial crime** is still High once both steps are working, and the bank’s board decides whether that’s enough.
- **Cyber attack:** without clean servers, core banking and payments could be down for days, and their limit is four hours. With them, the aim is still three days, so the boards set a separate limit or pay for a faster recovery.

# Risk appetite

## 2. Appetite

How much risk the group is willing to take. Each company adds its own, and can only be stricter.

| Area | Appetite | What that means | Limit | Risk | Met today? |
| --- | --- | --- | --- | --- | --- |
| Customer data reaching another company | Very low | No sharing unless it’s lawful and approved | None outside an approved interface | [RISK-01](risks.md#risk-01), [RISK-04](risks.md#risk-04) | Not checked |
| Data and security | Low | Controls are on from the start | No broken rule rated High or above without a signed exception in date | [RISK-01](risks.md#risk-01), [RISK-09](risks.md#risk-09) | **No.** 13 of [the 21](exceptions.md#gex-01), and [GEX-04](exceptions.md#gex-04) is rated in its own repo |
| Outages | Low | Critical services come back in time | Each tier’s times ([Technology 3](../docs/technology.md#3-recovery-tiers)), and the tolerance levels in [Risk 6](critical-operations.md#6-critical-operations) | [RISK-02](risks.md#risk-02) | Not known. No recovery test is recorded ([GEX-17](exceptions.md#gex-17)) |
| Change | Moderate | Worth taking if it’s tested and can be undone | No go-live with a must-fix condition open | [RISK-02](risks.md#risk-02) | Not known. Nothing is live on the platform, and changes to the 18 systems in use haven’t been checked |
| Service providers | Low | A supplier is checked first, and can be left | No critical workload without a tested exit plan ([STD-042.2](../standards/std-042-supplier-risk.md)) | [RISK-03](risks.md#risk-03) | **No.** No exit plan is tested ([GEX-06](exceptions.md#gex-06)) |
| Model risk, AI included | Low | AI recommends, and a person decides anything material | No unapproved model ([STD-029.1](../standards/std-029-approved-models.md)) | [RISK-05](risks.md#risk-05) | **No.** Two coding agents are in use unrated ([GEX-12](exceptions.md#gex-12)) |
| Financial crime | Very low | Every alert is looked at, and every report goes in on time | No report past its legal deadline | [RISK-07](risks.md#risk-07) | Not measured |
| Treating customers unfairly | Very low | Nobody loses out to a wrong or biased decision | No claim declined without a person ([STD-028](../standards/std-028-human-oversight.md)) | [RISK-08](risks.md#risk-08) | Not measured |
| Legal duties | Very low | Every duty is met on time, with proof | No duty late without a dated fix and a lawyer’s advice | [RISK-06](risks.md#risk-06) | **No.** No lawyer has looked at the gaps in [the 2027 plan](../compliance/plan.md) yet |
| Old systems | Low | A system is replaced before its support ends | No Critical or Important system past its support | [RISK-10](risks.md#risk-10) | Yes. The first one ends in 2027 ([systems](../systems/README.md)) |
| Fraud | Low | Nobody can take money alone | No payment made and approved by the same person | [RISK-11](risks.md#risk-11) | Not measured |

The limits only restate rules the group already has. Eugine agreed to them for this demo ([DEC-35](../decisions/dec-35-risk-appetite.md)). No board has approved any of this, because the group is made up.

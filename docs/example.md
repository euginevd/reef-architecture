# One rule, followed to its proof

A single rule, taken from the duty behind it to its proof. It’s the quickest way to see how the whole library fits. The rule is **customer data stays in Australia**. All of it is real code and real documents, for a made-up group.

![A duty to protect data ends up as a refused change](images/example.svg)

**The law doesn’t ask for this rule.** The Privacy Act says to protect personal information, and [sets conditions](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-8-app-8-cross-border-disclosure-of-personal-information) on disclosing it overseas. It has no blanket rule that data stays in Australia. Reef chose that in its policy, as its way to lower the risk.

| Step | What it says | Where it is |
| --- | --- | --- |
| 1. Law | Protect personal information properly | [OBL-11](../compliance/obligations.md#obl-11), from the Privacy Act |
| 2. Risk | Customer data is stolen, leaked or mixed between companies | [RISK-01](../risk/risks.md#risk-01) |
| 3. Policy | Reef’s own choice: Restricted information is stored and processed in Australia only | [POL-001.3](../policies/pol-001-information-security.md) |
| 4. Standard | Confidential and Restricted data is stored and processed in Sydney and Melbourne only | [STD-001](../standards/std-001-residency.md) |
| 5. Requirement | Confidential and Restricted data stays in Sydney and Melbourne | [REQ-02](requirements.md#req-02) |
| 6. Control | GR-01 allows Sydney, Melbourne and Singapore, and nowhere else. GR-08 keeps Confidential and Restricted data out of Singapore too | landing-zones, [guardrails.md](https://github.com/euginevd/landing-zones/blob/main/docs/standards/guardrails.md) |
| 7. Solution | aml-agents only accepts Sydney as its region, and keeps its copies in Melbourne | aml-agents, [variables.tf](https://github.com/euginevd/aml-agents/blob/main/infra/variables.tf) and [providers.tf](https://github.com/euginevd/aml-agents/blob/main/infra/providers.tf) |
| 8. Test | A storage bucket in the United States is refused. Confidential and Restricted data in Singapore is refused, and Internal data there is allowed | landing-zones, [GR-01.json](https://github.com/euginevd/landing-zones/blob/main/tests/policies/insecure/aws/GR-01.json) and [guardrails\_test.rego](https://github.com/euginevd/landing-zones/blob/main/policies/opa/guardrails/guardrails_test.rego) |
| 9. Proof | Tested with mocks, the third of the four levels | [Requirements](requirements.md), and [Assurance 2](assurance.md#2-evidence-levels) |
| If it goes wrong anyway | The steps people follow | landing-zones, [incident-response.md](https://github.com/euginevd/landing-zones/blob/main/docs/runbooks/incident-response.md) |

**What isn’t proven:** nobody has tried it in a live cloud. The checks run on made-up plans, and the workflows that would run them on a real change are switched off. There’s no test date here, because none is recorded.

**What following it turned up:** [STD-001](../standards/std-001-residency.md) covers Confidential data as well as Restricted. GR-08 only covered Restricted, so it was extended to both on 24 December 2026 ([decision 0083](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0083-confidential-residency.md)). It also turned up a log store planned for Singapore, which held Confidential data. Singapore’s logs now go to Sydney instead ([decision 0084](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0084-singapore-logs.md)), in code only.

**The same path works for any rule.** For “one company never sees another’s customers”, it goes from [OBL-11](../compliance/obligations.md#obl-11) and [RISK-01](../risk/risks.md#risk-01) to [POL-009.5](../policies/pol-009-privacy.md), [STD-010.1](../standards/std-010-interfaces.md) and [REQ-01](requirements.md#req-01). The control is separate accounts, networks and keys, and the test is one company’s role being refused by another’s storage.

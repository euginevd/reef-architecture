# Critical operations

## 6. Critical operations

The work each company can’t stop for long, and what it relies on. CPS 230 names most of these for a bank and a health insurer. Each company’s board sets three tolerance levels for each one: the longest it can be down, the most data it can lose and the least service it keeps up. Eugine agreed to the ones here on 24 December 2026, as this repo’s owner. No board has set them.

| ID | Company | Operation | Systems | Tier | Longest down | Most data lost | Least service |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="ops-01"></a>OPS-01 | Reef Bank | Payments, with clearing and settlement | Payments and cards, Core banking, Digital banking, Financial crime systems | Critical | 4 hours | 15 minutes | Urgent payments made by hand |
| <a id="ops-02"></a>OPS-02 | Reef Bank | Taking and managing deposits | Core banking, Digital banking | Critical | 4 hours | 15 minutes | Urgent withdrawals handled by hand, and phones answered |
| <a id="ops-03"></a>OPS-03 | Reef Bank | Customer enquiries | Customer records, Contact centre | Important | 24 hours | 4 hours | Phones answered |
| <a id="ops-04"></a>OPS-04 | Health Assist | Paying claims | Health claims system, Member system | Important | 24 hours | 4 hours | Urgent claims handled by hand |
| <a id="ops-05"></a>OPS-05 | Health Assist | Customer enquiries | Member system, Member app, Contact centre | Important | 24 hours | 4 hours | Phones answered |
| <a id="ops-06"></a>OPS-06 | UnderCover | Paying claims | Policy system, Contact centre, whatever holds claims today (not recorded yet), and travel-claims once it’s live | Important | 24 hours | 4 hours | Urgent claims handled by hand |
| <a id="ops-07"></a>OPS-07 | Group | The shared platform and staff sign-in, which the rest rely on | landing-zones, Microsoft Entra ID | Critical | 4 hours | 15 minutes | The emergency accounts work, so urgent fixes can go ahead |

- **How the tiers were checked:** a system’s recovery tier is never lower than the operation it holds up. That’s why the financial crime systems are Critical: a payment waits on their checks.
- **A cyber attack takes longer:** these times cover a failure. Cleaning up after ransomware could take three days ([Backup](../platforms/backup.md)), and CPS 230 expects the limits to hold in a severe event. Each board either sets a separate limit for it or pays for a faster recovery ([the 2027 plan](../compliance/plan.md)).
- **Payments don’t wait on Customer records.** They keep their own copy of what they need ([Data 7](../docs/data.md#7-data-by-system)).
- **Staff sign-in is Critical, and email isn’t.** Both come from Microsoft. Microsoft 365’s documents and email stay Important.
- **ServiceNow and GitHub are Important too.** The shared platform can run without them for four hours: an urgent fix uses the emergency accounts, is written on paper, and goes into both once they’re back.
- **The shared platform matches the bank,** because payments and deposits can’t come back before it does.
- **UnderCover isn’t regulated by APRA,** so [OPS-06](#ops-06) is the group’s own choice.
- **Custody:** CPS 230 also names it for a bank. It’s left out until someone says Reef Bank offers it.

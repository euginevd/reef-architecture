# Critical operations

## 6. Critical operations

The work each company can’t stop for long, and what it relies on. CPS 230 names most of these for a bank and a health insurer. Each company’s board sets three tolerance levels for each one: the longest it can be down, the most data it can lose and the least service it keeps up. The ones here are *proposed*, and no board has set them.

| ID | Company | Operation | Systems | Tier | Longest down | Most data lost | Least service |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="ops-01"></a>OPS-01 | Reef Bank | Payments, with clearing and settlement | Payments and cards, Core banking, Digital banking | Critical | 4 hours | 15 minutes | Urgent payments made by hand |
| <a id="ops-02"></a>OPS-02 | Reef Bank | Taking and managing deposits | Core banking | Critical | 4 hours | 15 minutes | Urgent withdrawals handled by hand, and phones answered |
| <a id="ops-03"></a>OPS-03 | Reef Bank | Customer enquiries | Customer records | Important | 24 hours | 4 hours | Phones answered |
| <a id="ops-04"></a>OPS-04 | Health Assist | Paying claims | Health claims system | Important | 24 hours | 4 hours | Urgent claims handled by hand |
| <a id="ops-05"></a>OPS-05 | Health Assist | Customer enquiries | Member system | Important | 24 hours | 4 hours | Phones answered |
| <a id="ops-06"></a>OPS-06 | UnderCover | Paying claims | Policy system, and travel-claims once it’s live | Important | 24 hours | 4 hours | Urgent claims handled by hand |
| <a id="ops-07"></a>OPS-07 | Group | The shared platform and staff sign-in, which the rest rely on | landing-zones, Microsoft 365 | Critical | 4 hours | 15 minutes | The emergency accounts work, so urgent fixes can go ahead |

- **The shared platform matches the bank,** because payments and deposits can’t come back before it does.
- **UnderCover isn’t regulated by APRA,** so [OPS-06](#ops-06) is the group’s own choice.
- **Custody:** CPS 230 also names it for a bank. It’s left out until someone says Reef Bank offers it.

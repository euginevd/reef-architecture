# Rules

The laws and rules each company has to meet. They were checked online on 24 December 2026.

## 1. Rules

| Rule | Reef Bank | UnderCover | Health Assist | The parent |
| --- | --- | --- | --- | --- |
| Cross-industry Prudential Standard (CPS) 230, operational risk, from the Australian Prudential Regulation Authority (APRA) | Yes | Through the group and its underwriter | Yes | Yes |
| CPS 234, APRA’s information security rule | Yes | Through the group and its underwriter | Yes | Yes |
| CPS 220, APRA’s risk management rule | Yes | Through the group | Yes | Yes |
| CPS 190, recovery and exit planning, and CPS 900, resolution planning | Yes. CPS 900 covers significant institutions, and ones with critical functions | Through the group | CPS 190 yes. CPS 900 only if APRA says it’s significant |  |
| APS 910, the bank deposit guarantee and one view of each customer | Yes | No | No | No |
| Financial Accountability Regime (FAR) | Yes | No, unless it becomes material to the parent | Yes | Yes |
| Privacy Act 1988 | Yes | Yes, medical claims are sensitive | Yes, nearly everything is sensitive |  |
| Anti-money laundering and counter-terrorism financing (AML/CTF) Act | Yes | No | No | No |
| Sanctions laws, on who nobody in Australia can deal with | Yes | Yes | Yes | Yes |
| Security of Critical Infrastructure (SOCI) Act 2018, for reporting cyber incidents | Yes. It covers banks with more than A$50 billion in assets | No, it doesn’t underwrite | Only if it has more than A$500 million in assets, which nobody has said |  |
| Cyber Security Act 2024, for reporting ransom payments | Yes | Yes, if turnover is over A$3 million | Yes |  |
| Scams Prevention Framework | Yes, mostly from 1 July 2027 | No | No | No |
| Consumer Data Right, sharing a customer’s data when they ask | Yes | No | No | No |
| Corporations Act 2001, the financial services licence | Yes | Yes, its own licence or its underwriter’s | Not for health insurance, which section 765A leaves out |  |
| Corporations Act 2001, whistleblowing | Yes | Yes, if it’s a public or a large company | Yes, if it’s a public or a large company | Yes, it’s listed |
| ASIC’s Regulatory Guide 271, complaints, and the scheme a customer can go to next | Yes, then the Australian Financial Complaints Authority (AFCA) | Yes, then AFCA | Not this guide. Complaints go to the Commonwealth Ombudsman |  |
| Disability Discrimination Act 1992, including apps and websites | Yes | Yes | Yes |  |
| Australian Securities Exchange (ASX) Listing Rules, telling the market | Through the listed parent | Through the listed parent | Through the listed parent | Yes, it’s the listed one |
| National Consumer Credit Protection Act 2009, lending responsibly | Yes | No | No | No |
| Private Health Insurance Act 2007 | No | No | Yes | No |
| Payment Card Industry Data Security Standard (PCI DSS), a card scheme rule and not a law | Yes | Customers pay on a payment company’s own page, so the card number never reaches it ([Card data](../designs/cards.md)) | The same as UnderCover | No |

- **Blank for the parent:** nobody has confirmed it, so a lawyer does by 30 June 2027.
- **The parent counts too:** CPS 230 applies to an authorised non-operating holding company ([Context 1](../docs/context.md#1-group)). As head of the group, the parent has to see that it’s applied appropriately across every company, including those APRA doesn’t regulate. So the shared platform and the big cloud providers are managed like material service providers.
- **Data stays apart:** companies can’t share sensitive information such as health data with each other, health data never feeds pricing, and the bank’s suspicious matter data stays with its AML team, because letting a customer find out (tipping off) is an offence.
- **Automated decisions:** since 10 December 2026, each privacy policy must say which decisions a computer makes or helps with, where they could significantly affect a person.
- **Not mapped yet, and likely to apply:** APRA’s APS 222 (dealings between related companies), CPS 510 (governance), CPS 511 (pay) and CPS 520 (fit and proper people), product design and distribution, unfair contract terms, the Insurance Contracts Act, the tax file number rule, the ePayments Code, the Spam Act, the Do Not Call Register Act, and modern slavery reporting. The chief risk officer asks a lawyer about the four APRA standards by 31 January 2027. The rest get a duty and an owner by 30 April.
- **Not mapped yet, and not sure:** APRA’s CPG 235 guide on data risk, climate reporting, workplace surveillance laws, SWIFT’s security program, each industry’s code of practice, the Children’s Online Privacy Code, and the state laws on health records in New South Wales, Victoria and the ACT. A lawyer says which ones apply by 30 June 2027.
- **What doesn’t apply:** the Infosec Registered Assessors Program ([Assurance 11](../docs/assurance.md#11-irap)), and ISO 27001 certification, which the group chose not to do ([DEC-24](../decisions/dec-24-iso-27001.md)).

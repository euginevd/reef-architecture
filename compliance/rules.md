# Rules

The laws and rules each company has to meet, what covers each one, and how the group would prove it. The first five rules, the APRA deadlines and the data breach one were already here. Everything else is *proposed*, and was checked online on 24 December 2026. It’s a map for architects and not legal advice, so a real group’s lawyers would confirm it.

## 1. Rules

| Rule | Reef Bank | UnderCover | Health Assist |
| --- | --- | --- | --- |
| Cross-industry Prudential Standard (CPS) 230, operational risk, from the Australian Prudential Regulation Authority (APRA) | Yes | Through the group and its underwriter | Yes |
| CPS 234, APRA’s information security rule | Yes | Through the group and its underwriter | Yes |
| CPS 220, APRA’s risk management rule | Yes | Through the group | Yes |
| Financial Accountability Regime (FAR) | Yes | No, unless it becomes material to the parent | Yes |
| Privacy Act 1988 | Yes | Yes, medical claims are sensitive | Yes, nearly everything is sensitive |
| Anti-money laundering and counter-terrorism financing (AML/CTF) Act | Yes | No | No |
| Security of Critical Infrastructure (SOCI) Act 2018, for reporting cyber incidents | Yes. It covers banks with more than A$50 billion in assets | No, it doesn’t underwrite | Not checked. Insurers have their own test |
| Cyber Security Act 2024, for reporting ransom payments | Yes | Yes, if turnover is over A$3 million | Yes |
| Scams Prevention Framework | Yes, mostly from 1 July 2027 | No | No |
| Consumer Data Right, sharing a customer’s data when they ask | Yes | No | No |
| Corporations Act 2001, the financial services licence | Yes | Yes, its own licence or its underwriter’s | Not checked |
| Private Health Insurance Act 2007 | No | No | Yes |
| Payment Card Industry Data Security Standard (PCI DSS), a card scheme rule and not a law | Yes | Customers pay on a payment company’s own page, so the card number never reaches it ([Card data](../designs/cards.md)) | The same as UnderCover |

- **The parent counts too:** CPS 230 applies to an authorised non-operating holding company ([Context 1](../docs/context.md#1-group)). As head of the group, the parent has to see that it’s applied appropriately across every company, including those APRA doesn’t regulate. So the shared platform and the big cloud providers are managed like material service providers.
- **Data stays apart:** companies can’t share sensitive information such as health data with each other, health data never feeds pricing, and the bank’s suspicious matter data stays with its AML team, because letting a customer find out (tipping off) is an offence.
- **Automated decisions:** since 10 December 2026, each privacy policy must say which decisions a computer makes or helps with, where they could significantly affect a person.
- **What doesn’t apply:** the Infosec Registered Assessors Program ([Assurance 11](../docs/assurance.md#11-irap)), and ISO 27001 certification, which the group chose not to do ([DEC-24](../decisions/dec-24-no-iso-27001-certification.md)).

# Deadlines

## 3. Deadlines

Who gets told, and by when. The clock starts when the company becomes aware of it.

| When | Who is told | By when |
| --- | --- | --- |
| A material security incident | APRA | 72 hours (CPS 234) |
| A material control weakness | APRA | 10 business days (CPS 234), if it can’t be fixed in time |
| A material operational risk incident | APRA | 72 hours (CPS 230) |
| A critical operation outside its tolerance | APRA | 24 hours (CPS 230) |
| A new or changed agreement for a critical service | APRA | 20 business days (CPS 230) |
| A material offshoring arrangement, new or significantly changed | APRA | Before it starts (CPS 230) |
| A significant breach of a prudential rule | APRA | 10 business days for the bank, or straight away if it’s about its financial position. As soon as practicable for the health fund |
| A significant breach of the risk framework | APRA | 10 business days (CPS 220) |
| A cyber incident with a significant impact on banking services | Australian Cyber Security Centre | 12 hours. If that’s by phone, in writing within another 84 hours (SOCI Act) |
| Any other reportable cyber incident | Australian Cyber Security Centre | 72 hours. If that’s by phone, in writing within another 48 hours (SOCI Act) |
| A ransom payment | Australian Signals Directorate | 72 hours from making it, or from finding out someone made it for the company (Cyber Security Act) |
| A suspected data breach | Nobody yet. The company finds out whether it’s an eligible one | 30 days to work it out (Privacy Act) |
| An eligible data breach | The privacy regulator and the people affected | As soon as practicable |
| A suspicious matter, Reef Bank only | Australian Transaction Reports and Analysis Centre (AUSTRAC) | 3 business days, or 24 hours for terrorism financing |
| Cash of A$10,000 or more, or money sent to or from overseas, Reef Bank only | AUSTRAC | 10 business days |
| Card numbers stolen, Reef Bank only | The bank’s card acquirer and the card schemes | Straight away. Their exact times are in the bank’s agreements, which nobody has checked |
| Anything that would move the share price, such as a serious breach | The Australian Securities Exchange (ASX), through the parent | Straight away (Listing Rule 3.1) |
| An incident or complaint that affects UnderCover’s underwriter | The underwriter | The time in the agreement, which isn’t settled |
| A complaint | The customer gets an answer | 30 calendar days, or 21 for hardship (RG 271). Health Assist’s own time isn’t checked |
| A payment found to be a scam, Reef Bank only | The bank it went to, to ask for it back | 3 business hours ([Scams](../designs/scams.md)). BPAY, SWIFT and credit card payments are as soon as practicable |
| Another bank’s request about a scam payment into a Reef Bank account | The bank that asked | 1 business hour, with the account restricted ([Scams](../designs/scams.md)) |
| A reportable breach of a financial services licence | Australian Securities and Investments Commission (ASIC) | 30 days (Corporations Act) |
| A change to an accountable person or the accountability map | APRA and ASIC | 30 days (FAR) |

The affected company’s risk team sends each one, except the agreement and offshoring notices, which come from group risk. The bank’s AML/CTF compliance officer sends everything that goes to AUSTRAC. The head of payments sends the ones for scams and card numbers. The group chief executive approves anything for the ASX. A fault in the shared platform can mean a notice from more than one company.

### Regular reports

| What | Who it goes to | By when | Who sends it |
| --- | --- | --- | --- |
| The board’s risk management declaration, for the bank and the health fund. A lawyer confirms whether the parent needs one | APRA | 3 months after balance date, or 4 for some ([CPS 220](https://www.apra.gov.au/standards/cps-220)) | Chief risk officer |
| The risk appetite, risk strategy and business plan, each time a board approves or changes one in a way that matters | APRA | 10 business days (CPS 220) | Chief risk officer |
| The register of material service providers | APRA | Yearly (CPS 230). The first was due on 1 October 2025. The next date isn’t confirmed, and nobody has recorded that the first was sent | Chief risk officer |
| Open banking reports | ACCC | Twice a year. The next looks due on 30 January 2027, which nobody has confirmed | Reef Bank’s head of customer operations |
| A senior officer’s yearly sign-off of the scam policies | Kept by the bank ([Scams](../designs/scams.md)) | Not set yet | Reef Bank’s chief executive |
| Hospital treatment data | The health department | Monthly, within 20 weeks of the month’s end ([Hospitals and Medicare](../designs/hospitals.md)) | Health Assist’s head of health claims |
| The compliance report, Reef Bank only | AUSTRAC | 30 September. A lawyer confirms it, because AUSTRAC’s page couldn’t be read | AML/CTF compliance officer |

## 7. Coming up

| Date | What changes | Who it touches |
| --- | --- | --- |
| 31 March 2027 | The scams industry code commences. The government announced a move to 1 July on 21 December 2026, and a lawyer confirms whether the law itself has changed | Reef Bank |
| 10 May 2027 | The Consumer Data Standards say the customer has to be sent straight to the bank’s app where they have it ([Open banking](../designs/sharing.md)) | Reef Bank |
| 30 June 2027 | Three parts of the scam policies are due: how risk is assessed, how intelligence is assessed, and how suppliers are kept to it | Reef Bank |
| 1 July 2027 | Most [Scams Prevention Framework](https://www.asic.gov.au/regulatory-resources/scams/scams-prevention-framework) duties start, and the Australian Financial Complaints Authority (AFCA) takes scam complaints | Reef Bank |
| 30 September 2027 | Scam training for staff, then every 12 months | Reef Bank |
| 31 October 2027 | *Proposed only:* a new APRA report on critical operations and material service providers, [CRS 230.0](https://www.apra.gov.au/news-and-publications/consultation-new-reporting-standard-streamline-collection-information). The first would be due on 1 December | Reef Bank and Health Assist |
| 10 December 2027 | The [Children’s Online Privacy Code](https://www.oaic.gov.au/privacy/privacy-registers/privacy-codes/childrens-online-privacy-code) starts. A lawyer says whether any customer app is covered | Every company |
| End of 2027 | More scam duties are expected | Reef Bank |
| 31 December 2027 | The last day phone banking and branches can go without the name check, if they don’t have the technology yet | Reef Bank |
| 1 January 2028 | The new CPS 510, governance, starts. It asks for a board skills matrix and a conflicts policy | Reef Bank, Health Assist and the parent |

The group’s own dates are in [Roadmap 3](../docs/roadmap.md#3-fixed-dates).

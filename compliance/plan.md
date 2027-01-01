# The 2027 plan

The known gaps in the duties and the live systems, who closes each one and by when. A gap that breaks one of the group’s own rules has a draft in [the exceptions](../risk/exceptions.md#51-register), and some are only there. Eugine agreed to the dates and owners for this demo ([DEC-36](../decisions/dec-36-2027-plan.md)). No board has approved them, and none of the work is done.

**A gap here means this repo has nothing to show.** The company may have it somewhere else, so each owner looks first. In each quarter, **Goes first** holds what brings down a risk or an exception that’s Too high. Only a board can move those dates. By 28 February each owner says what they can’t get done, and the chief risk officer moves the rest.

![What’s Too high goes first, and only a board can move those dates](../docs/images/plan-2027.svg)

## By quarter

Each line sits under its first date, and some have later steps too. The duties come second, because the law asks for most of them today.

<details>
<summary><b>January to March</b></summary>

**Goes first**

| By | Gap | Next step | Who |
| --- | --- | --- | --- |
| 31 January 2027 | All of these | Find out which gaps are real, and decide with a lawyer whether a regulator has to be told. The lawyer also confirms when the scams rules start, 31 March or 1 July ([the deadlines](deadlines.md#3-deadlines)), and how APS 222, CPS 510, CPS 511 and CPS 520 apply. The group board hears the answer | Chief risk officer |
| 31 January 2027 | [OBL-14](obligations.md#obl-14), [OBL-28](obligations.md#obl-28) | Find the bank’s money laundering risk assessment and program, and check that it screens for sanctions. If there isn’t one, write it by 31 March. Find the date of the last independent review, and ask the lawyer when the next evaluation is due. UnderCover and Health Assist check their own payments for sanctions too | AML/CTF compliance officer, with each company’s chief executive |
| 31 January 2027 | Coding agents may reach live systems, and nobody has checked ([GEX-12](../risk/exceptions.md#gex-12)) | Find out what they can reach, and take away what they don’t need | Chief information officer |
| 31 January 2027 | [OBL-07](obligations.md#obl-07): nobody watches alerts at night | Put a security person on call every night and weekend, until a provider starts | CISO |
| 28 February 2027 | No exception is signed ([the register](../risk/exceptions.md#51-register)) | Sign or refuse each one that’s High or Too high, and the rest by 31 March. A board decides the Too high ones | Each one’s approver |
| 28 February 2027 | Nobody manages staff laptops and phones ([GEX-08](../risk/exceptions.md#gex-08)) | Ask for the money. Cover admins and staff on Critical systems by 30 June, and everyone by 30 November | CISO |
| 28 February 2027 | The security tools, customer sign-in and what’s open to the internet haven’t been checked | Do the first round of [live system checks](baseline.md). The rest follow by 30 September | CISO |
| 28 February 2027 | No clean servers to recover the data centres’ systems on | Cost them, and take the choice to the boards with the tolerance levels. Have them ready by 30 September | Head of cloud |
| 28 February 2027 | No AI model or system has been rated | Hold the model risk committee’s first meeting and check the suppliers of the allowed models, then rate both coding agents by 30 June, and each of the group’s own before it goes live ([GEX-12](../risk/exceptions.md#gex-12)) | Chief risk officer |
| 28 February 2027 | Nobody has shown where Cloudflare opens customers’ traffic ([GEX-07](../risk/exceptions.md#gex-07)) | Find the setting, and limit it to Australia if it isn’t already | Cloud security architect |
| 31 March 2027 | [OBL-02](obligations.md#obl-02) | Write each company’s [continuity plan](../templates/continuity-plan.md), then exercise it by 30 June | Each company’s chief executive |
| 31 March 2027 | [OBL-03](obligations.md#obl-03) | Assess the first six suppliers, and compare their contracts with CPS 230, which has covered older ones since 1 July 2026. Do the rest by 30 September, with one exit rehearsed. A lawyer says whether any APRA exemption applies. Rehearse one for each other Critical operation by 23 December | Each supplier’s owner, with the chief risk officer signing |
| 31 March 2027 | [OBL-06](obligations.md#obl-06): no control is proven in a live cloud | Switch on the landing zone, so arch-desk’s build can start on it on 6 April. The bank’s data area and the backup account follow by 31 May. By 30 September, date each result in [Requirements](../docs/requirements.md). The first AI agents, the data warehouse and the backup of bought services all wait for it too | Head of cloud |

**Duties**

| By | Duty | Next step | Who |
| --- | --- | --- | --- |
| 15 January 2027 | [OBL-18](obligations.md#obl-18) | Find out whether the next open banking report is due on 30 January, and send it on time | Reef Bank’s head of customer operations |
| 31 January 2027 | [OBL-17](obligations.md#obl-17) | Confirm the bank has joined AFCA for scams, and join if it hasn’t | Reef Bank’s chief executive |
| 31 January 2027 | [OBL-03](obligations.md#obl-03) | Find out whether APRA got the 2025 register of service providers, send it if not, and confirm the next date | Chief risk officer |
| 28 February 2027 | [OBL-11](obligations.md#obl-11) | Give each company a privacy policy that says which decisions a computer makes or helps with | Privacy officer |
| 28 February 2027 | [OBL-18](obligations.md#obl-18) | Pick how open banking is run, in time for the 10 May change | Reef Bank’s chief executive |
| 28 February 2027 | [OBL-01](obligations.md#obl-01), [OBL-09](obligations.md#obl-09) | Finish a [business impact analysis](../templates/business-impact.md) for each of the seven critical operations. Then take the tolerance levels, the risk strategy and the appetite to each board, and send APRA what it approves within 10 business days. Ask each one to set a separate limit for a cyber attack, or pay for a faster recovery | Chief risk officer |
| 31 March 2027 | [OBL-26](obligations.md#obl-26) | Agree the rule in [Incidents](../risk/incidents.md), with a stand-in and a time limit | Group chief executive, with the head of legal |
| 31 March 2027 | [OBL-04](obligations.md#obl-04), [OBL-29](obligations.md#obl-29) | Take information security, service providers and speaking up to their approvers, then the other ten by 30 June | Each policy’s owner |
| 31 March 2027 | [OBL-17](obligations.md#obl-17) | The [scams design](../designs/scams.md) is funded, and its build is under way | Reef Bank’s head of financial crime |

**Everything else**

| By | Gap | Next step | Who |
| --- | --- | --- | --- |
| 31 January 2027 | Nobody has said what holds UnderCover’s travel claims or its customer records today | Name each one, and give it a file in [systems/](../systems/README.md) | UnderCover’s head of claims operations |
| 31 January 2027 | The group risk committee, the investment committee and the change advisory board have no members | Name each one’s chair and members, and how many have to be there. The risk committee comes first, because it approves [GEX-07](../risk/exceptions.md#gex-07), [GEX-08](../risk/exceptions.md#gex-08), [GEX-09](../risk/exceptions.md#gex-09), [GEX-11](../risk/exceptions.md#gex-11), [GEX-17](../risk/exceptions.md#gex-17) and [GEX-20](../risk/exceptions.md#gex-20) | Chief risk officer |
| 31 January 2027 | arch-desk still holds the rules from before 24 December 2026 | Load today’s, before anyone relies on a review | Enterprise architect |
| 31 January 2027 | Agents already merge their own work ([GEX-01](../risk/exceptions.md#gex-01)) | Sign the exception or refuse it. Eugine has agreed to it ([DEC-37](../decisions/dec-37-agents-merge.md)), and the CISO hasn’t | CISO, who approves it |
| 28 February 2027 | [Data warehouse](../systems/data-warehouse.md), off by 30 June 2028 | Cost the [move](../designs/warehouse.md), and list every report and table | Head of data |
| 28 February 2027 | No AI system has a model owner ([STD-026.1](../standards/std-026-agent-ownership.md)) | Name one for each in [Risk 8](../risk/ai-systems.md) | Each business owner |
| 31 March 2027 | Nobody has said what happens to payments when the scam check is down, or how fast it has to be | Decide both, and test them with the [design](../designs/scams.md) | Head of payments |
| 31 March 2027 | Older cloud accounts nobody has counted, and nothing is recorded that scans them ([GEX-21](../risk/exceptions.md#gex-21)) | Count them, name an owner for each, and switch on each cloud’s own checks until Wiz is on | Head of cloud |
| 31 March 2027 | No repo has a class, so each one counts as Restricted ([POL-004.2](../policies/pol-004-data-handling.md)) | Have each repo’s owner [class it](../docs/coding-agents.md#class-of-each-repo), and block Claude Enterprise on the ones that aren’t Internal | Chief information officer |
| 31 March 2027 | BeyondTrust and HashiCorp Vault have no switch-off date | Set one, and have both off by 30 June ([GEX-16](../risk/exceptions.md#gex-16)) | Head of cloud |

</details>

<details>
<summary><b>April to June</b></summary>

**Goes first**

| By | Gap | Next step | Who |
| --- | --- | --- | --- |
| 30 April 2027 | Nothing stops a Restricted file leaving ([GEX-09](../risk/exceptions.md#gex-09)) | Design Purview’s rules and label files, warn by 30 June, and block by 30 September | Cloud security architect |
| 30 April 2027 | No night-time provider | Pick one through the [third-party lifecycle](../docs/suppliers.md) | CISO |
| 30 June 2027 | Nobody has shown where Microsoft 365, ServiceNow and GitHub process data ([GEX-07](../risk/exceptions.md#gex-07)), or who holds the keys to those and the other bought services ([GEX-20](../risk/exceptions.md#gex-20)) | Get a written answer from each, and fix the settings by 23 December | Chief information officer |
| 30 June 2027 | Admins use their everyday laptops for admin work | Separate machines for Entra ID, CyberArk and backup admins, then the rest by 30 September ([GEX-18](../risk/exceptions.md#gex-18)) | Head of cloud |
| 30 June 2027 | The group has no copy of its bought services’ data | Switch on the backup of Microsoft 365, ServiceNow and GitHub, then the rest by 30 September ([GEX-15](../risk/exceptions.md#gex-15)) | Head of cloud |
| 30 June 2027 | No recovery test is recorded | Test payments and core banking, then the rest by 30 September ([GEX-17](../risk/exceptions.md#gex-17)) | Chief information officer |
| 30 June 2027 | Four kinds of record have no keeping time, and complaints and call recordings have no owner or main system | Settle all three ([Data 2](../docs/data.md#2-retention), [GEX-19](../risk/exceptions.md#gex-19)) | Privacy officer |

**Duties**

| By | Duty | Next step | Who |
| --- | --- | --- | --- |
| 30 April 2027 | [OBL-10](obligations.md#obl-10) | Compare the [accountability split](accountability.md#4-accountability) with the regime’s own list, and say who the privacy officer reports to | Chief risk officer |
| 30 April 2027 | [OBL-21](obligations.md#obl-21) | Ask the bank’s card acquirer which assessment it needs, and when the last one was | Head of payments |
| 30 April 2027 | [OBL-20](obligations.md#obl-20), [OBL-23](obligations.md#obl-23) | Compare the health fund’s rules, and each company’s complaints process, with what’s done today | Each company’s chief executive |
| 30 April 2027 | [OBL-05](obligations.md#obl-05) | Agree the classes for Microsoft 365, ServiceNow and GitHub | Chief information officer |
| 30 April 2027 | [OBL-15](obligations.md#obl-15) | Point landing-zones’ incident runbook at [Incidents](../risk/incidents.md) | CISO |
| 10 May 2027 | [OBL-18](obligations.md#obl-18) | Open banking sends customers to the bank’s app. A bought, hosted product runs it until the API gateway is in. If it won’t be ready, the bank tells the ACCC before the day | Reef Bank’s head of customer operations |
| 30 June 2027 | [Laws not mapped yet](rules.md#1-rules) | Give the likely ones a duty and an owner by 30 April, then ask a lawyer about the rest | Chief risk officer |
| 30 June 2027 | [OBL-19](obligations.md#obl-19) | Write down the licence arrangement with the underwriter | UnderCover’s chief executive |
| 30 June 2027 | [OBL-17](obligations.md#obl-17) | The last three scam policies are written | Reef Bank’s head of financial crime |
| 30 June 2027 | [OBL-07](obligations.md#obl-07): no incident plan has been tried | Practise a ransomware attack with [the guide](../risk/incidents.md). Before that, print the paper contact list, and check that every public website says how to report a hole | CISO |

**Everything else**

| By | Gap | Next step | Who |
| --- | --- | --- | --- |
| 30 April 2027 | No penetration test is recorded for the apps customers use now | Test Digital banking first, then UnderCover website and Member app by 30 June. Ask whether the bank expects a CORIE exercise ([Testing](testing.md)) | CISO, with an outside tester |
| 30 April 2027 | Nothing finds security holes in laptops or network devices ([GEX-21](../risk/exceptions.md#gex-21)) | Pick a tool, scan the firewalls first and the rest by 30 September | Head of cloud |
| 30 April 2027 | Nobody has approved the secure settings ([GEX-22](../risk/exceptions.md#gex-22)) | Approve them for each kind of machine and service, and pick the tool that allows only approved software | Enterprise security architect |
| 30 April 2027 | Nobody has said what filters email, or whether faked email is refused | Check all the group’s domains, and fix what’s missing ([STD-054.4](../standards/std-054-secure-settings.md)) | Head of security operations |
| 31 May 2027 | The goals have no targets, and some of the board report’s measures have no number yet | Set the targets, and say where each number will come from | Group chief executive, with the chief risk officer |
| 31 May 2027 | Nobody has said whether the group has cyber insurance | Find out what it covers, and tell the board | Head of finance |
| 31 May 2027 | Nobody has said which payment company UnderCover and Health Assist use | Name it, and put it through the [third-party lifecycle](../docs/suppliers.md) | Head of finance |
| 31 May 2027 | No forensic or legal firm is signed up for an incident | Pick both through the [third-party lifecycle](../docs/suppliers.md) | CISO, with the head of legal |
| 31 May 2027 | Nobody knows whether payments or core banking need CyberArk to run, or which phone and network carriers the group uses | Find out, and add them to the [suppliers](../risk/service-providers.md) if they’re material | Heads of payments and banking operations, with the head of cloud for the carriers |
| 31 May 2027 | Some standards have no test, and [Testing](testing.md) lists them | Pick one for each | Enterprise architect |
| 31 May 2027 | Nobody has written down what the bank does about a payment the customer didn’t make | Write it down, and check it against the ePayments Code ([Scams](../designs/scams.md)) | Reef Bank’s head of financial crime |
| 30 June 2027 | The group’s own teams have no agreement with the bank or the health fund ([SUP-23](../risk/service-providers.md#sup-23), [SUP-24](../risk/service-providers.md#sup-24)) | Write both, and tell APRA if it has to know | Chief information officer and chief risk officer |
| 30 June 2027 | Nobody has listed AI inside bought products, or models that aren’t AI | Ask every supplier, list both and rate them ([Risk 8](../risk/ai-systems.md#8-ai-systems)) | Head of model risk |
| 30 June 2027 | Nobody has checked Cloudflare’s own set-up | Check it against the approved settings ([STD-054](../standards/std-054-secure-settings.md)) | Cloud security architect |
| 30 June 2027 | No date for new cryptography on stored-data keys and data-centre links | Set one ([Technology 8](../docs/technology.md#8-cryptography)) | Enterprise security architect |
| 30 June 2027 | [Payments and cards](../systems/payments.md), off by 31 December 2029 | Recommend what replaces it, with a cost, for the full path in [Approvals](../docs/approvals.md). Go to tender by 30 September, and pick a product by 31 March 2028 ([the design](../designs/payments.md)) | Head of payments |

</details>

<details>
<summary><b>July to September</b></summary>

**Goes first**

| By | Gap | Next step | Who |
| --- | --- | --- | --- |
| 1 July 2027 | [OBL-17](obligations.md#obl-17) | The name check, scam checks, holds and reversals are live and tested. It’s sooner if the lawyer says the law still starts on 31 March | Reef Bank’s head of financial crime, with the head of payments |

**Duties**

| By | Duty | Next step | Who |
| --- | --- | --- | --- |
| 31 July 2027 | [OBL-22](obligations.md#obl-22), [OBL-24](obligations.md#obl-24) | Compare today’s lending and core banking systems with the law | Heads of lending and banking operations |
| 31 August 2027 | [OBL-25](obligations.md#obl-25) | Say who holds the recovery and exit plan, and link it to the critical operations | Chief risk officer |
| 30 September 2027 | [OBL-08](obligations.md#obl-08) | The first independent test of the controls | CISO, with an outside specialist |
| 30 September 2027 | [OBL-17](obligations.md#obl-17) | Staff have had scam training | Reef Bank’s head of financial crime |

**Everything else**

| By | Gap | Next step | Who |
| --- | --- | --- | --- |
| 31 July 2027 | Today’s AI models could end on 22 September | Test newer versions, swap them in and log the change ([STD-029.3](../standards/std-029-approved-models.md)) | Each app’s team, with the head of cloud |
| 31 August 2027 | Nobody has compared the rules with ASD’s Essentials for cloud | Compare them, and add what’s missing to [ASD Essentials](essentials.md) | Cloud security architect |
| 30 September 2027 | [Data warehouse](../systems/data-warehouse.md) | The first reports run on the new platform | Head of data |
| 30 September 2027 | [Core banking](../systems/core-banking.md), off by 30 June 2031 | Write the requirements, and go to tender. Pick a product by 30 June 2028 | Head of banking operations |
| 30 September 2027 | The office and branch network has no design ([Network](../platforms/network.md)) | Design it, and say whether the bank runs cash machines | Head of cloud, with Reef Bank’s head of customer operations |

</details>

<details>
<summary><b>October to December</b></summary>

**Duties**

| By | Duty | Next step | Who |
| --- | --- | --- | --- |
| 31 December 2027 | [OBL-27](obligations.md#obl-27) | Test every customer app for accessibility | Each app’s owner |
| 31 December 2027 | [OBL-17](obligations.md#obl-17) | Phone banking and branches have the name check too | Reef Bank’s head of customer operations |

</details>

## Money

Nothing here is costed, so no board can approve it yet. Each owner brings a figure to the group board by 28 February 2027:

- **Clean recovery servers, backup of bought services and admin machines:** head of cloud.
- **The night-time provider, Microsoft Intune, and forensic and legal help:** CISO.
- **The scam controls, open banking and the data warehouse:** Reef Bank’s chief executive.
- **The shared platforms:** head of cloud, because [Costs](../docs/costs.md) leaves them out.

The [exceptions](../risk/exceptions.md#51-register) have their own dates.

*CISO is the chief information security officer. AFCA is the Australian Financial Complaints Authority, and the ACCC is the Australian Competition and Consumer Commission.*

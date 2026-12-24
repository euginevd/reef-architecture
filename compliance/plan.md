# The 2027 plan

Every known gap, who closes it and by when. The dates and owners are a plan, and nobody has agreed to them.

**A gap here means this repo has nothing to show.** The company may have it somewhere else, so each owner looks first.

## Already due

The law asks for these today, so they come before anything new.

| By | Duty | Next step | Who |
| --- | --- | --- | --- |
| 31 January 2027 | All of these | Find out which gaps are real, and decide with a lawyer whether a regulator has to be told ([the deadlines](deadlines.md#3-deadlines)). The group board hears the answer | Chief risk officer |
| 31 January 2027 | [OBL-17](obligations.md#obl-17) | Confirm the bank has joined AFCA for scams, and join if it hasn’t | Reef Bank’s chief executive |
| 31 January 2027 | [OBL-14](obligations.md#obl-14), [OBL-28](obligations.md#obl-28) | Find the bank’s money laundering risk assessment and program, and check it screens for sanctions. If there isn’t one, write it by 31 March | AML/CTF compliance officer |
| 28 February 2027 | [OBL-11](obligations.md#obl-11) | Give each company a privacy policy that says which decisions a computer makes or helps with | Privacy officer |
| 28 February 2027 | [OBL-18](obligations.md#obl-18) | Pick how open banking is run, in time for the 10 May change | Reef Bank’s chief executive |
| 28 February 2027 | [OBL-01](obligations.md#obl-01), [OBL-09](obligations.md#obl-09) | Take the tolerance levels, the risk strategy and the appetite to each board. Ask each one to set a separate limit for a cyber attack, or pay for a faster recovery | Chief risk officer |
| 31 March 2027 | [OBL-02](obligations.md#obl-02) | Write each company’s [continuity plan](../templates/continuity-plan.md), then exercise it by 30 June | Each company’s chief executive |
| 31 March 2027 | [OBL-04](obligations.md#obl-04), [OBL-29](obligations.md#obl-29) | Take all thirteen policies to their approvers, with information security, service providers and speaking up first | Each policy’s owner |
| 31 March 2027 | [OBL-03](obligations.md#obl-03) | Assess the first five suppliers, then the rest by 30 September. Rehearse one exit | Each supplier’s owner, with the chief risk officer signing |
| 31 March 2027 | [OBL-10](obligations.md#obl-10) | Compare the [accountability split](accountability.md#4-accountability) with the regime’s own list | Chief risk officer |
| 31 March 2027 | [OBL-21](obligations.md#obl-21) | Ask the bank’s card acquirer which assessment it needs, and when the last one was | CISO |
| 30 April 2027 | [OBL-20](obligations.md#obl-20), [OBL-23](obligations.md#obl-23) | Compare the health fund’s rules, and each company’s complaints process, with what’s done today | Each company’s chief executive |
| 30 June 2027 | [OBL-25](obligations.md#obl-25) | Say who holds the recovery and exit plan, and link it to the critical operations | Chief risk officer |
| 30 June 2027 | [OBL-05](obligations.md#obl-05) | Agree the classes for Microsoft 365, ServiceNow and GitHub | Chief information officer |
| 30 June 2027 | [OBL-15](obligations.md#obl-15) | Point landing-zones’ incident runbook at [Incidents](../risk/incidents.md) | CISO |
| 30 June 2027 | [Laws not mapped yet](rules.md#1-rules) | Ask a lawyer which ones apply | Chief risk officer |
| 30 June 2027 | [OBL-22](obligations.md#obl-22), [OBL-24](obligations.md#obl-24) | Compare today’s lending and core banking systems with the law | Heads of lending and banking operations |
| 30 June 2027 | [OBL-19](obligations.md#obl-19) | Write down the licence arrangement with the underwriter | UnderCover’s chief executive |
| 30 September 2027 | [OBL-08](obligations.md#obl-08) | The first independent test of the controls | CISO, with an outside specialist |
| 31 December 2027 | [OBL-27](obligations.md#obl-27) | Test every customer app for accessibility | Each app’s owner |

## Starting in 2027

| By | Duty | Next step | Who |
| --- | --- | --- | --- |
| 31 March 2027 | [OBL-17](obligations.md#obl-17) | The scams code starts. The [scams design](../designs/scams.md) is funded, and its build is under way | Reef Bank’s head of financial crime |
| 10 May 2027 | [OBL-18](obligations.md#obl-18) | Open banking sends customers to the bank’s app. A bought, hosted product runs it until the API gateway is in. If it won’t be ready, the bank tells the ACCC before the day | Reef Bank’s head of customer operations |
| 30 June 2027 | [OBL-17](obligations.md#obl-17) | The last three scam policies are written | Reef Bank’s head of financial crime |
| 1 July 2027 | [OBL-17](obligations.md#obl-17) | The name check, scam checks, holds and reversals are live and tested | Reef Bank’s head of financial crime, with the head of payments |
| 30 September 2027 | [OBL-17](obligations.md#obl-17) | Staff have had scam training | Reef Bank’s head of financial crime |

## Security

| By | Gap | Next step | Who |
| --- | --- | --- | --- |
| 31 January 2027 | [OBL-07](obligations.md#obl-07): nobody watches alerts at night | Put a security person on call every night and weekend, until a provider starts | CISO |
| 28 February 2027 | The security tools, customer sign-in and what’s open to the internet haven’t been checked | Do the first round of [live system checks](baseline.md). The rest follow by 30 September | CISO |
| 28 February 2027 | No clean servers to recover the data centres’ systems on | Cost them, and take the choice to the boards with the tolerance levels. Have them ready by 30 September | Head of cloud |
| 28 February 2027 | No AI model or system has been rated | Hold the model risk committee’s first meeting and rate the allowed models, then both coding agents by 30 June ([GEX-12](../risk/exceptions.md#gex-12)) | Chief risk officer |
| 31 March 2027 | No night-time provider | Pick one through the [third-party lifecycle](../docs/suppliers.md) | CISO |
| 31 March 2027 | Older cloud accounts nobody has counted | Count them, and name an owner for each | Head of cloud |
| 31 March 2027 | Nobody has said what filters email, or whether faked email is refused | Check all the group’s domains, and fix what’s missing ([STD-054.4](../standards/std-054-secure-settings.md)) | CISO |
| 31 March 2027 | BeyondTrust and HashiCorp Vault have no switch-off date | Set one, and have both off by 30 June ([GEX-16](../risk/exceptions.md#gex-16)) | Head of cloud |
| 30 June 2027 | Admins use their everyday laptops for admin work | Separate machines for Entra ID, CyberArk and backup admins, then the rest by 30 September ([GEX-18](../risk/exceptions.md#gex-18)) | Head of cloud |
| 30 June 2027 | Nobody has checked Cloudflare’s own set-up | Check it against the approved settings ([STD-054](../standards/std-054-secure-settings.md)) | CISO |
| 30 June 2027 | The group has no copy of its bought services’ data | Switch on the backup of Microsoft 365, ServiceNow and GitHub, then the rest by 30 September ([GEX-15](../risk/exceptions.md#gex-15)) | Head of cloud |
| 30 June 2027 | No recovery test is recorded | Test payments and core banking, then the rest by 30 September ([GEX-17](../risk/exceptions.md#gex-17)) | Chief information officer |
| 30 June 2027 | [OBL-07](obligations.md#obl-07): no incident plan has been tried | Practise a ransomware attack with [the guide](../risk/incidents.md) | CISO |
| 30 June 2027 | No date for new cryptography on stored-data keys and data-centre links | Set one ([Technology 8](../docs/technology.md#8-cryptography)) | CISO |
| 30 June 2027 | Four kinds of record have no keeping time, and complaints and call recordings have no owner | Settle both ([Data 2](../docs/data.md#2-retention)) | Privacy officer |
| 31 December 2027 | [OBL-06](obligations.md#obl-06): no control is proven in a live cloud | Switch on the landing zone, and date each result in [Requirements](../docs/requirements.md) | Head of cloud |

## Money

Nothing here is costed, so no board can approve it yet. Each owner brings a figure to the group board by 28 February 2027:

- **Clean recovery servers, backup of bought services and admin machines:** head of cloud.
- **The night-time provider, and Microsoft Intune:** CISO.
- **The scam controls and open banking:** Reef Bank’s chief executive.

The [exceptions](../risk/exceptions.md#51-register) have their own dates. [GEX-01](../risk/exceptions.md#gex-01) is signed or refused first, by 31 January 2027, because agents already merge.

*CISO is the chief information security officer. AFCA is the Australian Financial Complaints Authority, and the ACCC is the Australian Competition and Consumer Commission.*

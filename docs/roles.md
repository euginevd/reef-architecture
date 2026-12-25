# Roles

Who does what. [Section 2](#2-who-they-work-with) has the full list.

## 1. Cloud Security Architect

Turns the group’s security rules into the controls every project gets, on all three clouds. Owns the security design of landing-zones, and reviews designs, guardrail changes and exceptions. Never accepts a risk, which is the company’s call.

## 2. Who they work with

| Role | What they do |
| --- | --- |
| Group chief executive, and each company’s chief executive | Answer for their company’s risks, customers and critical operations |
| Chief information officer | Answers for technology, and the systems critical operations rely on |
| Chief information security officer (CISO) | Approves the security rules, and runs security for the group |
| Enterprise architect | Sets the group-wide rules, and owns this repo |
| Enterprise security architect | Writes the security rules, and looks after the security parts of this repo: Standards, Security and [Assurance 10](assurance.md#10-foundations) and [11](assurance.md#11-irap) |
| Cloud security architect | Designs the platform’s security ([section 1](#1-cloud-security-architect)) |
| Other domain architects, such as data and integration | Each looks after one area across every project |
| Solution architect | Designs one solution, and owns its doc |
| Solution security architect | Applies the security rules inside one app, and owns its Security tab |
| Each company | Accepts its own risk, at the level in [Risk 3](../risk/strategy.md#3-levels). Its board stays answerable for its security |
| Chief risk officer | Looks after the risk strategy, the registers, the obligations and the AI rules, and leads the governance, risk and compliance team |
| Privacy officer | Owns the privacy policy, and signs each privacy impact assessment |
| Group risk committee | Watches the risks, and approves an exception when the approver owns it. Who’s on it, and how many have to be there, is due by 31 January 2027 |
| Model risk committee | Rates and approves every AI system before it’s used |
| Head of model risk | Leads the AI and model checks, and reports to the chief risk officer |
| Security engineering, and the identity team | Run the keys and the sign-in, and approve guardrail changes |
| Procurement | Runs tenders and contracts |
| System and business owners | Own one system each, its costs and its fixes. [systems/](../systems/README.md) names them |
| Head of security operations | Runs the team that watches for attacks, and leads high incidents ([Incidents](../risk/incidents.md)) |
| Head of cloud | Runs the platform, and leads high outages |
| Data owners | Decide who sees their data, and how long it’s kept ([Data 5](data.md#5-data-owners)) |
| AML/CTF compliance officer | Owns the bank’s money laundering program, and sends its reports |
| Head of legal | Leads legal advice, and picks the outside legal firm for incidents with the CISO |
| Head of internal audit | Leads internal audit, which checks all of it independently, and reports to the audit committee |

The enterprise architect decides the target state, the order of the work and which group-wide rules go to the review board. The group pays for the role, not the projects, so project work can’t take it over.

## 3. RACI

A RACI matrix shows who does the work (R, responsible), who answers for it (A, accountable), who gives advice first (C, consulted) and who gets told (I, informed). Each row has one A, in the table or in the list under it.

| Work | Enterprise architect | Enterprise security architect | Cloud security architect | Solution architect | Solution security architect | Architecture review board | Company risk owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Group principles and standards | R | C | C | I | I | A | C |
| Group security rules | C | R | C | I | I | I | I |
| Platform guardrails | I | C | R | I | I | I | I |
| A solution’s design | C | I | C | A, R | R | I | I |
| Design review | R | C | C | R | R | A | I |
| Exception to a principle | C | C | C | R | C | A | C |
| Exception to a security rule | I | C | C | R | R | I | C |
| Accepting residual risk | I | C | C | C | R | I | A |
| Impact assessment | C | C | R | R | C | A | I |
| Monthly health check | A, R | C | C | I | I | I | I |

- **Group principles and standards:** the owner named on the file is accountable where it isn’t the review board.
- **Group security rules:** the CISO is accountable.
- **Platform guardrails:** the head of cloud is accountable, and security engineering approves each change.
- **Exception to a security rule:** the rule’s owner is accountable ([Risk 5](../risk/exceptions.md#5-exceptions)).
- **Going live:** the change advisory board decides, after the design is passed and the risk is accepted.
- **Company risk owner:** the person at the level set in [Risk 3](../risk/strategy.md#3-levels).

Running it day to day brings in other people:

| Work | Accountable | Does the work | Asked first | Told |
| --- | --- | --- | --- | --- |
| An incident | CISO, or the chief information officer for an outage | Security operations and the platform team | The system’s owner, privacy and legal | The company’s chief executive |
| Telling a regulator | The company’s chief executive | Its risk team | CISO, privacy and legal | Group board |
| Checking a supplier | Chief risk officer | Relationship owner, with risk challenging it | CISO and procurement | The operation’s owner |
| Fixing security holes | CISO | The system’s team | Platform team | The system’s owner |
| Testing recovery | Chief information officer | The app’s team | The operation’s owner | Chief risk officer |

Each policy has its owner and approver in [Policies](../policies/README.md). The rows in [risk/](../risk/risks.md) and [compliance/](../compliance/accountability.md) name theirs, so they aren’t repeated here.

## 4. Cast

**These people are made up.** They play the roles above in the group’s examples and demos, and the same name always means the same person in the same role. They go by first name only. The demos’ customers aren’t listed. None of them has signed anything in this repo.

| Name | Role | In the examples |
| --- | --- | --- |
| Grace | Enterprise architect | Sponsors arch-desk |
| Alex | Enterprise security architect | Chairs the review board when it’s Grace’s own project |
| Sam | Solution architect | Designs arch-desk |
| Imogen | Solution security architect | Writes its threat model with Sam |
| Hugo | Cloud security architect | Signs its threat model |
| Tess | Head of cloud | Sits on the review board |
| Margot | Investment committee’s chair | Approves the money |
| Ingrid | Head of finance | Releases the money |
| Marcus | Delivery director | Runs the project management office |
| Petra | Project manager | Runs the arch-desk project |
| Ravi | Tech lead | Leads arch-desk’s build |
| Tara | Engineer | Builds arch-desk’s AI agents |
| Joel | Support lead | Takes arch-desk on once it’s live |
| Farid | Chief risk officer | Signs the AI and supplier checks |
| Leila | Privacy officer | Signs the privacy assessment |
| Noor | Model owner | Answers for arch-desk’s AI |
| Owen | Supplier relationship owner | Looks after the AI suppliers |
| Jordan | Application admin | Runs arch-desk day to day |
| Dana | Senior claims handler | Approves claims in travel-claims |
| Kofi | Claims handler | Decides claims in travel-claims |
| Elise | Claims handler | Decides claims in travel-claims |
| Theo | AI engineer | Looks after the agents in travel-claims |

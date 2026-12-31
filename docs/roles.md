# Roles

Who’s who across the group, where they sit and who decides what. **The people are made up.** They play these roles in the group’s examples and demos, and none of them has signed anything in this repo.

![The board sits at the top, the three companies and the group functions report to the chief executive, and each person is under the role they answer to](images/people.svg)

The lines are who reports to whom. The senior ones come from [Accountability](../compliance/accountability.md) and [Context 3](context.md#3-organisation). A role with no name is one no example has needed yet.

## 1. Who’s in each phase

It uses [aml-agents](https://github.com/euginevd/aml-agents) as the example, from Maeve’s idea to switching it off. It shows who would do each part, and isn’t a record of anyone’s yes. What goes in and comes out of each phase is in [Delivery lifecycle](lifecycle.md).

| Phase | Who does the work | Who says yes |
| --- | --- | --- |
| 1. Initiate | Maeve (AML analyst) has the idea | Ruth (head of financial crime) backs it as the sponsor, or doesn’t |
| 2. Business case | Bridget (business analyst) writes it with Ruth (head of financial crime), who owns it and signs it | The architecture review board, to buy or build. Then whoever approves the money, which is the investment committee under Margot on the full path |
| 3. Mobilise | Marcus (delivery director) and Petra (project manager) | Ingrid (head of finance) releases the design money. Then Ruth (head of financial crime) signs the plan |
| 4. Design | Sam (solution architect) and Imogen (solution security architect). Hugo (cloud security architect), Leila (privacy officer) and Farid (chief risk officer) sign their checks | The architecture review board, and the model risk committee because it uses AI |
| 5. Build and test | Ravi (tech lead), Tara (engineer) and a tester | A second person on every change. Then Ruth (head of financial crime) accepts the test results |
| 6. Transition | Petra (project manager), Ravi (tech lead) and Joel (support lead) | The architecture review board, then the change advisory board |
| 7. Operate | Joel (support lead). Ruth (head of financial crime) checks the benefits | Ruth (head of financial crime), as the system’s owner |
| 8. Retire | Joel (support lead) and Leila (privacy officer) | Ruth (head of financial crime), then the change advisory board |

Grace (enterprise architect) chairs the architecture review board. Alex (enterprise security architect), Hugo (cloud security architect), Tess (head of cloud) and Priya (data architect) sit on it, with someone from the company and an integration architect ([Assurance 4](assurance.md#4-design-reviews)).

## 2. Everyone

<a id="4-cast"></a>In this order: the business, money and projects, architects, risk and privacy, build, then run. They go by first name only, and the same name always means the same person in the same role. The demos’ customers aren’t listed.

| Name | Role | Company | What they do |
| --- | --- | --- | --- |
|  | Group chief executive | Group | Runs the group, and answers for its risks |
|  | Each company’s chief executive | Each company | Answers for their company’s risks, customers and critical operations |
| Ruth | Head of financial crime | Reef Bank | Owns the bank’s financial crime systems. Sponsors aml-agents |
| Maeve | Anti-money laundering (AML) analyst | Reef Bank | Decides each AML alert. Has the idea for aml-agents |
|  | AML/CTF compliance officer | Reef Bank | Owns the bank’s money laundering program, and sends its reports |
|  | Head of claims operations | UnderCover | Owns travel-claims |
| Dana | Senior claims handler | UnderCover | Approves claims in travel-claims |
| Kofi | Claims handler | UnderCover | Decides claims in travel-claims |
| Elise | Claims handler | UnderCover | Decides claims in travel-claims |
|  | System and business owners | Each company | Own one system each, its costs and its fixes. [systems/](../systems/README.md) names them |
|  | Data owners | Each company | Decide who sees their data, and how long it’s kept ([Data 5](data.md#5-data-owners)) |
| Margot | Investment committee’s chair | Group | Approves the money on the full path ([Approvals](approvals.md)) |
| Ingrid | Head of finance | Group | Releases the money |
| Marcus | Delivery director | Group | Runs the project management office, and picks the project manager |
| Bridget | Business analyst | Group | Writes business cases with their sponsors. The sponsor owns each one and signs it |
| Petra | Project manager | Group | Runs a project: its plan, team, dates and risks. Runs arch-desk’s |
|  | Procurement | Group | Runs tenders and contracts |
|  | Head of people | Group | Looks after hiring, conduct, pay and training |
|  | Chief information officer | Group | Answers for technology, and the systems critical operations rely on |
| Grace | Enterprise architect | Group | Sets the group-wide rules, and owns this repo. Sponsors arch-desk |
| Priya | Data architect | Group | Looks after data across every project. Other areas, such as integration, have their own architect |
| Sam | Solution architect | Group | Designs one solution, and owns its doc. Designs arch-desk |
| Alex | Enterprise security architect | Group | Writes the security rules, and looks after the security parts of this repo: Standards, Security and [Assurance 10](assurance.md#10-foundations) and [11](assurance.md#11-irap). Chairs the review board when it’s Grace’s own project |
| Hugo | Cloud security architect | Group | Turns the security rules into the controls every project gets, on all three clouds. Owns the security design of landing-zones, and never accepts a risk. Signs threat models |
| Imogen | Solution security architect | Group | Applies the security rules inside one app, and owns its Security tab. Writes the threat model with Sam |
| Farid | Chief risk officer | Group | Looks after the risk strategy, the registers, the obligations and the AI rules, and leads the governance, risk and compliance team. Signs the AI and supplier checks |
| Leila | Privacy officer | Group | Owns the privacy policy, and signs each privacy impact assessment |
|  | Chief information security officer (CISO) | Group | Approves the security rules, and runs security for the group |
|  | Head of model risk | Group | Leads the AI and model checks |
|  | Group risk committee | Group | Watches the risks, and approves an exception when the approver owns it. Who’s on it, and how many have to be there, is due by 31 January 2027 |
|  | Model risk committee | Group | Rates and approves every AI system before it’s used |
|  | Head of legal | Group | Leads legal advice, and picks the outside legal firm for incidents with the CISO |
|  | Head of internal audit | Group | Leads internal audit, which checks all of it independently |
| Ravi | Tech lead | Group | Owns how a system is built. Leads arch-desk’s build |
| Tara | Engineer | Group | Builds arch-desk’s AI agents |
| Theo | AI engineer | Group | Looks after the agents in travel-claims |
| Tess | Head of cloud | Group | Runs the platform, and leads high outages. Sits on the review board |
|  | Security engineering, and the identity team | Group | Run the keys and the sign-in, and approve guardrail changes |
|  | Head of security operations | Group | Runs the team that watches for attacks, and leads high incidents ([Incidents](../risk/incidents.md)) |
| Joel | Support lead | Group | Takes a system on once it’s live. Takes on arch-desk |
| Jordan | Application admin | Group | Runs arch-desk day to day |
| Noor | Model owner | Group | Answers for arch-desk’s AI |
| Owen | Supplier relationship owner | Group | Looks after the AI suppliers |

- **Accepting a risk:** each company accepts its own, at the level in [Risk 3](../risk/strategy.md#3-levels). Its board stays answerable for its security.
- **The enterprise architect** decides the target state, the order of the work and which group-wide rules go to the review board. The group pays for the role, not the projects, so project work can’t take it over.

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

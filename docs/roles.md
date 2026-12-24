# Roles

Who does what. [Section 2](#2-who-they-work-with) has every role. Section 1 is the one these docs are written from.

## 1. Cloud Security Architect

It keeps the cloud platform secure for every company, by turning the group’s security rules into controls each project gets from day one.

The role also covers security for the AI that runs on the platform.

- **Owns:** the security design of landing-zones, which covers guardrails, identity, the data perimeter, keys and logging.
- **Helps write:** the group’s security rules, so they can be built in all three clouds.
- **Reviews:** each design that lands on the platform, changes to guardrails, and requests for an exception.
- **Leaves to others:** accepting risk, which is the company’s call, and the design inside each app.

## 2. Who they work with

| Role | What they do |
| --- | --- |
| Chief information security officer (CISO) | Approves the security rules, and runs security for the group |
| Enterprise architect | Sets the group-wide rules, and owns this repo |
| Enterprise security architect | Writes the security rules, and looks after the security parts of this repo: Standards, Security and [Assurance 10](assurance.md#10-foundations) and [11](assurance.md#11-irap) |
| Other domain architects, such as data and integration | Each looks after one area across every project |
| Solution architect | Designs one solution, and owns its doc |
| Solution security architect | Applies the security rules inside one app, and owns its Security tab |
| Each company | Accepts its own risk, at the level in [Risk 3](../risk/strategy.md#3-levels). Its board stays answerable for its security |
| Internal audit | Checks all of it independently |
| Chief risk officer | Looks after the risk strategy, the registers, the obligations and the AI rules, and leads the governance, risk and compliance team |
| Privacy officer | Owns the privacy policy, and signs each privacy impact assessment |
| Model risk committee | Rates and approves every AI system before it’s used |
| Head of security operations | Runs the team that watches for attacks, and leads high incidents ([Incidents](../risk/incidents.md)) |
| Head of cloud | Runs the platform, and leads high outages |
| Data owners | Decide who sees their data, and how long it’s kept ([Data 5](data.md#5-data-owners)) |
| AML/CTF compliance officer | Owns the bank’s money laundering program, and sends its reports |
| Head of internal audit | Leads the third line, and reports to the audit committee |

The enterprise architect decides the target state, the order of the work and which group-wide rules go to the review board. The group pays for the role, not the projects, so project work can’t take it over. How much of the week stays on strategy isn’t set yet.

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
| Checking a supplier | Chief risk officer | Relationship owner | CISO and procurement | The operation’s owner |
| Fixing security holes | CISO | The system’s team | Platform team | The system’s owner |
| Testing recovery | Head of cloud | The app’s team | The operation’s owner | Chief risk officer |

Each policy has its owner and approver in [Policies](../policies/README.md). The rows in [risk/](../risk/risks.md) and [compliance/](../compliance/accountability.md) name theirs, so they aren’t repeated here.

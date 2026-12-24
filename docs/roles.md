# Roles

Who does the architecture work, starting with the role these docs are written from.

## 1. Cloud Security Architect

Eugine’s role. It keeps the cloud platform secure for every company, by turning the group’s security rules into controls each project gets from day one.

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
| Privacy officer | Owns the privacy policy, and signs each privacy impact assessment (*proposed*) |
| Model risk committee | Rates and approves every AI system before it’s used |

The enterprise architect decides the target state, the order of the work and which group-wide rules go to the review board. The group pays for the role, not the projects, so project work can’t take it over (*proposed*). How much of the week stays on strategy isn’t set yet.

## 3. RACI

A RACI matrix shows who does the work (R, responsible), who answers for it (A, accountable), who gives advice first (C, consulted) and who gets told (I, informed). Each row has one A, in the table or in the list under it. The split is proposed, and follows what the docs already say.

| Work | Enterprise architect | Enterprise security architect | Cloud security architect | Solution architect | Solution security architect | Architecture review board | Company risk owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Group principles and standards | R | C | C | I | I | A | C |
| Group security rules | C | R | C | I | I | I | I |
| Platform guardrails | I | C | R | I | I | I | I |
| A solution’s design | C | I | C | A, R | R | I | I |
| Design review | R | C | C | R | R | A | I |
| Exception to a principle | C | C | C | R | C | A | C |
| Exception to a security rule | I | C | A | R | R | I | C |
| Accepting residual risk | I | C | C | C | R | I | A |
| Impact assessment | C | C | R | R | C | A | I |
| Monthly health check | A, R | C | C | I | I | I | I |

- **Group security rules:** the CISO is accountable.
- **Platform guardrails:** the head of cloud is accountable, and security engineering approves each change.
- **Going live:** the change advisory board decides, after the design is passed and the risk is accepted.
- **Company risk owner:** the person at the level set in [Risk 3](../risk/strategy.md#3-levels).

Each policy has its owner and approver in [Policies 2](../policies/README.md#2-register). The rows in [risk/](../risk/risks.md) and [compliance/](../compliance/accountability.md) name theirs, so they aren’t repeated here.

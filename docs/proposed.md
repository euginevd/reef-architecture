# What’s still proposed

Everything on this page is a proposal until Eugine agrees to it. It’s the only list, so other pages don’t repeat the mark. Anything not here was agreed, or is a fact from somewhere else.

**Rules**

- **Principles, standards and patterns:** the IDs, file names, whys, examples and owners, which are must and which are should, and how each merged rule is split into parts. The step-by-step detail in the ten new patterns. The names and the merge itself were agreed.
- **[STD-049](../standards/std-049-vulnerability-management.md):** when the clock starts. Its times were agreed.
- **[STD-031.3](../standards/std-031-agent-evaluation.md):** leaving out a risk an agent can’t have, with a reason. In its [procedure](https://github.com/euginevd/landing-zones/blob/main/docs/runbooks/ai-red-team.md), what counts as serious, the attacks by hand for an agent rated High, and when to run it again. The ten risks, six attacks, three tries and the stop on release were agreed.
- **Policies:** the words, owners, approvers and dates of all thirteen, apart from the 12 clauses of [POL-001](../policies/pol-001-information-security.md), which are in use.
- **Rules changed in the audit:** the CIS Benchmarks in [STD-054](../standards/std-054-secure-settings.md), other models in [POL-002](../policies/pol-002-responsible-ai.md), sanctions, fraud and bribes in [POL-011](../policies/pol-011-financial-crime.md), “agent” meaning any AI system, [STD-007.3](../standards/std-007-data-retention.md), [STD-009.3](../standards/std-009-company-isolation.md), what counts as critical in [STD-049](../standards/std-049-vulnerability-management.md), admin machines in [STD-014](../standards/std-014-read-only.md), [STD-053](../standards/std-053-accessible.md), [STD-054](../standards/std-054-secure-settings.md), who assesses a supplier, the exception for a long-lived key in [STD-015](../standards/std-015-credentials.md), the small payment limit in [PAT-008](../patterns/pat-008-agent-tools.md), a direct link before the gateway in [PAT-002](../patterns/pat-002-integration.md), and the chief risk officer owning [STD-042](../standards/std-042-supplier-risk.md).
- **Requirements:** the owner and proof of [REQ-11](requirements.md#req-11).

**Risk and compliance**

- **Registers:** the IDs, owners and levels in [Risk 4](../risk/risks.md#4-risks), and which seven are the top risks.
- **Exceptions:** every draft, apart from [GEX-01](../risk/exceptions.md#gex-01), with its owner, what lowers the risk, and its end date. So is who approves each kind of exception.
- **Incidents:** everything in [Incidents](../risk/incidents.md) that a law doesn’t set, and the clean servers and three-day aim in [Backup](../platforms/backup.md).
- **AI models:** a new family from a supplier already on the list joins it without the model risk committee ([Technology 2](technology.md#2-ai-models)).
- **AI ratings:** the [three levels, and how the model risk committee works](../risk/ai-systems.md#how-theyre-rated), arch-desk’s Medium, and the Medium for the [coding agents](coding-agents.md#rating).
- **Suppliers:** which ones are material, and the order to assess them.
- **Live systems:** the [checks](../compliance/baseline.md), and their order.
- **Board report:** the eleven measures, their owners and their targets.
- **Compliance:** the owner of each obligation, the accountability split, who tests what, and how often. The first five rules, APRA’s deadlines and the one for an eligible data breach were agreed. So were the laws themselves, which are real.

**Design**

- **Designs:** everything in [designs/](../designs/README.md), apart from what a law or a scheme asks for, and who can see medical details at the [underwriter](../designs/underwriter.md).
- **Blueprints:** the patterns and standards each one names, the detail in the five with no code yet, and what the AI part of the [web app](../blueprints/web-app.md#the-ai-part) has.
- **Platforms:** [delivery](../platforms/delivery.md) and [operations](../platforms/operations.md) as areas of their own, the owner of the [AI](../platforms/ai.md), [data](../platforms/data.md) and [integration](../platforms/integration.md) pages, the size and speed of the [security operations centre](../platforms/monitoring.md) and what it has to catch, the [backup](../platforms/backup.md) of the three bought services, and Microsoft Intune.
- **Systems:** the owners, tiers, names, costs, dates and plans, apart from what the three solutions’ own docs set. The classes of Microsoft 365, ServiceNow and GitHub.
- **Data and connections:** the data model, core banking holding loan accounts, the retention table where no law sets it, the class and tier of the shared platforms, the data owners, which system holds what, and the interface list.
- **Decisions:** the numbers, the owners, and how long each is good for. The reasons, what was turned down and the downsides in [DEC-26](../decisions/dec-26-api-gateway.md) to [DEC-34](../decisions/dec-34-customer-signin.md), and the reasons in [DEC-06](../decisions/dec-06-ai-models.md), [DEC-11](../decisions/dec-11-arch-desk.md) and [DEC-25](../decisions/dec-25-master-copy.md), and in the older records DEC-03, 07, 08, 09, 10 and 13.

**Governance**

- **[Delivery lifecycle](lifecycle.md):** the inputs, activities, roles, outputs and gate of each phase, when work goes back a phase, and the steps inside each one. The quarterly [ranking](approvals.md#ranking) and the [benefits check](lifecycle.md#7-operate) were agreed.
- **[Coding agents](coding-agents.md):** the path, what each phase means, a pilot before the rollout, and the order of work. So are the [class of each repo](coding-agents.md#class-of-each-repo), most code being Internal in [Data 1](data.md#1-classes), and its date of 31 March 2027. The tools and the other dates were agreed.
- **Review board:** who’s on it, how a review is booked, how often it meets, who has to be there, who settles a disagreement, and how arch-desk fits in ([Assurance 4](assurance.md#4-design-reviews)).
- **Roles:** the [people](roles.md#2-everyone) and who’s in [each phase](roles.md#1-whos-in-each-phase), both RACI tables, who answers for complaints, hardship and paying customers back, who pays for the enterprise architect, the privacy officer’s part, the owners of the assumptions, and the enterprise architect owning the roadmap.
- **[Org chart](roles.md):** where everyone sits below the senior roles, the privacy officer and head of model risk reporting to the chief risk officer, the data architect beside the solution architect under the enterprise architect, and the enterprise architect and delivery director under the chief information officer.
- **Money and suppliers:** the paths and limits in [Approvals](approvals.md), and the steps in the [third-party lifecycle](suppliers.md).
- **Forms:** the list, the questions and who signs.
- **Goals:** how each one is measured ([Context 2](context.md#2-drivers)).
- **Ratings:** the capabilities, their systems, how well each works today and its target ([Business 1.1](business.md#11-maturity)).
- **Roadmap:** the order, the rough dates, and when each stage is reached.
- **This repo:** calling it an enterprise security architecture reference, the file formats and the pictures.

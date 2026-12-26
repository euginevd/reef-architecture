# Delivery lifecycle

How a project runs, from the first idea to switching it off. Every project takes the same eight phases, and a small one just goes through them faster.

![A project gets a yes before it’s funded, built and switched on](images/delivery.svg)

What comes out of one phase goes into the next. The gate is who says yes before the next phase starts. [Roles](roles.md) says who everyone is, and arch-desk’s [journey](https://github.com/euginevd/arch-desk/blob/main/docs/journey/README.md) shows one made-up project going through all eight.

| Phase | Inputs | Activities | Roles | Outputs | Gate |
| --- | --- | --- | --- | --- | --- |
| 1. Initiate | A problem or an idea | Someone writes down what they need and why | Sponsor | A request in ServiceNow | The sponsor backs it, or doesn’t |
| 2. Business case | The request | Cost, benefit and risk are worked out, and buying is compared with building. On the middle and full paths, it’s then [ranked](approvals.md#ranking) against the others waiting for money | Sponsor, business analyst, and whoever approves the money | An approved [business requirements document](../templates/requirements.md) and budget | The architecture review board agrees to buy or build. Then whoever approves the money on its path does ([Approvals](approvals.md)) |
| [3. Mobilise](#3-mobilise) | The approved budget | A project manager is named, and brings in the team | Delivery director, project manager, head of finance | A plan with names and dates, a cost code and a list of project risks | The head of finance releases the money for the design, and the sponsor signs the project plan |
| [4. Design](#4-design) | The business requirements and the plan | The detailed requirements are agreed, then the design is drawn and checked. If it needs a supplier, one is [picked](suppliers.md) | Solution architect, solution security architect, and whoever signs each assessment | A signed [solution design](../templates/solution-design.md), its [threat model](../templates/threat-model.md), and the privacy, AI and supplier assessments it needs ([Templates](../templates/README.md)) | The architecture review board, at its [first review](assurance.md#4-design-reviews). The model risk committee too, if it uses AI |
| [5. Build and test](#5-build-and-test) | The signed design and its conditions | It’s built in small steps, from dev to test, and each step is tested | Tech lead, engineers, tester, platform engineer | A tested release, dated test results, the security sign-off, support guides and the updated design | A person reviews every change ([STD-022](../standards/std-022-change-control.md)). The business owner accepts the test results |
| [6. Transition](#6-transition) | The tested release and its results | The support team takes it on, staff are trained and it goes live | Project manager, tech lead, support lead | A signed [go-live checklist](../templates/go-live.md), an approved change and a page in [Systems](../systems/README.md) | The review board, at its second review. Then the change advisory board |
| [7. Operate](#7-operate) | The live system and its support guides | It’s watched, patched, tested and paid for. After six months, its benefits are checked | The system’s owner, support lead, and the sponsor for the benefits check | Dated evidence, incident records, the benefits check, and a yearly keep, replace or retire | The system’s owner, with the monthly [health check](assurance.md#6-health-check) |
| [8. Retire](#8-retire) | The choice to retire it | People move off it, records are kept or destroyed, and access is cut | The system’s owner, support lead, privacy officer | Proof that the data and access are gone, and what was learnt | The system’s owner. Then the change advisory board |

- **Stopping is fine:** a project can end at any yes, and the reason is written down.
- **The sponsor** answers for the result until go-live. After that, the system’s owner does, and the sponsor keeps one job: the [benefits check](#7-operate).
- **Two boards:** the architecture review board checks designs. Some companies call it a design authority. The change advisory board approves changes to live systems. Both stand outside the project.

**Going back a phase:**

| What happened | Where it goes |
| --- | --- |
| A small design change, like swapping a library | The solution architect signs it off, and updates the design or the decision record |
| A bigger one, like a new data flow or supplier | Back to the architecture review board, before it’s built |
| A test finds something the design didn’t cover | The two solution architects fix the design first |
| Cost or dates slip past what was agreed | The steering committee. If it needs more money, whoever approved the budget |
| A must-fix condition is still open at the second review | Back to Build and test |
| A check fails on go-live day | Back a version, and another day is picked |

## 3. Mobilise

- **Project office:** the project management office names the project manager, turns the request into a project and sets how it reports.
- **Money:** the sponsor owns the cost code. The design money comes first, and the build money once the first review says go. An allowance for surprises is spent only if the steering committee agrees.
- **Buying:** the project manager raises a purchase requisition and the sponsor approves it. It becomes a purchase order, and finance pays an invoice only when it matches the order and the work is done.

## 4. Design

1. **Ask:** a short questionnaire, a kickoff, then workshops on how people will use it, its data and systems, and its security. The answers go in one requirements log, and the sponsor signs it.
2. **Start from what’s there:** the [blueprints](../blueprints/README.md), [patterns](../patterns/), [standards](standards.md) and past [decisions](../decisions/README.md). Then the cloud provider’s guidance, suppliers’ documents and the group’s specialists.
3. **Compare:** two or three options for each big choice, with a decision record saying why one won.
4. **Try the risky parts:** in a sandbox, with made-up data. Everywhere else in the cloud, people can look and not change anything ([STD-014](../standards/std-014-read-only.md)).
5. **Write it up** on the [solution design form](../templates/solution-design.md), and [book the review](assurance.md#4-design-reviews).

## 5. Build and test

- **Cloud accounts:** the tech lead asks in ServiceNow, and the system’s owner approves. The platform team checks and merges the request in landing-zones. Out come the accounts, a repo, a deploy role and a budget ([the eight steps](https://github.com/euginevd/landing-zones#workload-vending)).
- **One change:** a branch, a pull request, the scans and tests, and a second person’s yes. The pipeline takes it to dev, then to test. Nobody changes an account by hand.
- **Faults:** each one gets a level. Serious ones are fixed and tested again before go-live. The sponsor can accept a small one, with a date to fix it.

## 6. Transition

1. **Set up production:** through the same pipeline, with a second reviewer.
2. **Hand over:** the support team works beside the builders, and fixes practice faults from the guides.
3. **Rehearse the way back,** and time it.
4. **Get both yeses:** the second review, then the change request. The change advisory board looks at the test results, the security sign-off, the way back and the support guides.
5. **Go live** in a planned window, with a quick check after.
6. **Accept it:** the builders fix what breaks for the first weeks. Then the support lead and the system’s owner sign that they’ve taken it on, and the project closes.

## 7. Operate

- **Benefits check:** six months after go-live, the sponsor compares what the business case promised with what happened, and tells whoever approved the money. If it fell short, they agree to fix it by a date, accept it or retire the system.
- **Every month:** the owner looks at the cost, the time it was up, open risks and, for AI, how well it’s doing.
- **Tests and reviews:** their dates are in [Compliance 5](../compliance/testing.md#5-testing), and patching times are in [STD-049](../standards/std-049-vulnerability-management.md).
- **Changes come in three sizes:**

| Size | Such as | Where it goes |
| --- | --- | --- |
| Small | A patch, or a new version of an approved AI model that passed its tests | A standard change in ServiceNow |
| Medium | A new feature or data flow | The solution architect checks the design, and the review board may look too. Then the change advisory board |
| Big | New money, a new supplier or a major redesign | A new idea, back at phase 1 |

- **Replacing it:** a yearly “replace” starts a new project at phase 1, where buying may win. The new project pays for the move and for running both, plans how data and people cross over, and moves them in waves. The old system stays in Operate until then ([STD-052](../standards/std-052-switch-off.md)).

## 8. Retire

1. **Tell people** the date, and what to use instead.
2. **Keep** the records the law or the [data page](data.md) asks for, and check that they open.
3. **Switch it off** for a short time before anything is deleted, in case someone still needs it.
4. **Destroy the rest,** backups and keys included. The privacy officer signs that personal data is gone.
5. **Cut access,** and close the accounts through [landing-zones](https://github.com/euginevd/landing-zones/blob/main/docs/guides/servicenow.md#close-a-cloud-account).
6. **End** the supplier contracts and the cost code, and mark the system retired in [Systems](../systems/README.md).

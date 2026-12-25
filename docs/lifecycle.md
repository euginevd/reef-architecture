# Delivery lifecycle

How a project runs, from the first idea to switching it off. Every project takes the same eight phases, and a small one just goes through them faster.

![A project gets a yes before it’s funded, built and switched on](images/delivery.svg)

What comes out of one phase goes into the next. The gate is who says yes before the next phase starts, and who does the work is in [Roles](roles.md).

| Phase | Inputs | Activities | Gate | Outputs |
| --- | --- | --- | --- | --- |
| 1. Initiate | A problem or an idea | Someone writes down what they need and why | The sponsor backs it, or doesn’t | A request in ServiceNow |
| 2. Business case | The request | Cost, benefit and risk are worked out, and buying is compared with building | The architecture review board agrees to buy or build. Then whoever approves the money on its path does ([Approvals](approvals.md)) | An approved [business requirements document](../templates/requirements.md) and budget |
| 3. Mobilise | The approved budget | A project manager is named, and brings in the team | The head of finance releases the money for the design, and the sponsor signs the project plan | A plan with names and dates, a cost code and a list of project risks |
| 4. Design | The business requirements and the plan | The detailed requirements are agreed, then the design is drawn and checked. If it needs a supplier, one is [picked](suppliers.md) | The architecture review board, at its [first review](assurance.md#4-design-reviews). The model risk committee too, if it uses AI | A signed [solution design](../templates/solution-design.md), its [threat model](../templates/threat-model.md), and the privacy, AI and supplier assessments it needs ([Templates](../templates/README.md)) |
| 5. Build and test | The signed design and its conditions | It’s built in small steps, from dev to test, and each step is tested | A person reviews every change ([STD-022](../standards/std-022-change-control.md)). The business owner accepts the test results | The tested system, dated test results and support guides |
| 6. Transition | The tested system and its results | The support team takes it on, staff are trained and it goes live | The review board, at its second review. Then the change advisory board | A signed [go-live checklist](../templates/go-live.md), an approved change and a page in [Systems](../systems/README.md) |
| 7. Operate | The live system and its support guides | It’s watched, patched, tested and paid for | The system’s owner, with the monthly [health check](assurance.md#6-health-check) | Dated evidence, incident records, and a yearly keep, replace or retire |
| 8. Retire | The choice to retire it | People move off it, records are kept or destroyed, and access is cut | The system’s owner. Then the change advisory board | Proof that the data and access are gone, and what was learnt |

- **Stopping is fine:** a project can end at any yes, and the reason is written down.
- **Going back:** a big change to a live system starts again at phase 1.
- **The sponsor** answers for the result until go-live. After that, the system’s owner does.

**Worked example:** arch-desk’s [journey](https://github.com/euginevd/arch-desk/blob/main/docs/journey/README.md) follows one made-up project along the way.

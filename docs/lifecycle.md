# Delivery lifecycle

How a project runs, from the first idea to switching it off. Every project takes the same eight phases, and a small one just goes through them faster.

![A project gets a yes before it’s funded, built and switched on](images/delivery.svg)

| Phase | What happens | Who decides | What comes out |
| --- | --- | --- | --- |
| 1. Initiate | Someone writes down what they need and why | The sponsor backs it, or doesn’t | A request in ServiceNow |
| 2. Business case | Cost, benefit and risk, and buying compared with building | Whoever approves the money on its path ([Approvals](approvals.md)) | A [business requirements document](../templates/requirements.md) and an approved budget |
| 3. Mobilise | A project manager, a team, a plan and a cost code | The sponsor | A plan with names and dates |
| 4. Design | The design, the threat model and the assessments. If it needs a supplier, one is [picked](suppliers.md) | The architecture review board, at its [first review](assurance.md#4-design-reviews). The model risk committee too, if it uses AI | A signed [solution design](../templates/solution-design.md), and any conditions |
| 5. Build and test | It’s built in small steps, from dev to test, and each step is tested | A person reviews every change ([STD-022](../standards/std-022-change-control.md)). The business owner accepts the test results | A tested system, with dated results |
| 6. Transition | The support team takes it on, staff are trained and it goes live | The review board, at its second review. Then the change advisory board | A signed [go-live checklist](../templates/go-live.md), and a page in [Systems](../systems/README.md) |
| 7. Operate | It’s watched, patched, tested and paid for | The system’s owner, with the monthly [health check](assurance.md#6-health-check) | Dated evidence, and a yearly keep, replace or retire |
| 8. Retire | People move off it, records are kept or destroyed, and access is cut | The system’s owner. Then the change advisory board | Proof that it’s done, and what was learnt |

- **Stopping is fine:** a project can end at any yes, and the reason is written down.
- **Going back:** a big change to a live system starts again at phase 1.
- **The sponsor** answers for the result until go-live. After that, the system’s owner does.

**Worked example:** arch-desk’s [journey](https://github.com/euginevd/arch-desk/blob/main/docs/journey/README.md) follows one made-up project along the way.

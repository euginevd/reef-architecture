# Third-party lifecycle

How the group picks a supplier, runs it and leaves it. Banks call the whole run the third-party lifecycle, and the picking part sourcing or procurement. What a supplier has to meet is in [POL-006](../policies/pol-006-service-providers.md), and the ones the group has are in [Risk 7](../risk/service-providers.md#7-service-providers).

![A supplier is checked before it’s signed, watched while it runs, and can always be left](images/suppliers.svg)

| Step | What happens | Who leads | What it leaves behind |
| --- | --- | --- | --- |
| 1. Requirements | Say what’s needed and how critical it is, then compare buying with building ([PRI-003](../principles/pri-003-buy-first.md)) | Business owner | [Business requirements document](../templates/requirements.md) (BRD), and a [business impact analysis](../templates/business-impact.md) if a critical operation relies on it |
| 2. Tender | Ask the market who’s out there with a request for information (RFI). Send a shortlist the requirements in a request for proposal (RFP) | Procurement | The RFP and the answers |
| 3. Scoring | Score every answer the same way, then see a demo or a trial from the top two. A trial uses made-up data | Business owner, with architecture and security | Part 2 of the [business requirements document](../templates/requirements.md) |
| 4. Risk check | Look at the supplier’s security, its finances, the companies it relies on and how the group would leave. It can stop the top scorer | The relationship owner fills it in and risk challenges it. Neither can have scored the answers | [Supplier risk assessment](../templates/supplier.md), and a [privacy impact assessment](../templates/privacy-impact.md) if it holds personal information |
| 5. Sign-off | Recommend one, have internal audit review it if it outsources a critical operation, agree the contract and tell the regulator if it’s material ([Compliance 3](../compliance/deadlines.md#3-deadlines)) | Business owner recommends, and the chief risk officer signs the risk | Signed contract, exit plan and a row in the register ([Risk 7](../risk/service-providers.md#7-service-providers)) |
| 6. Running | Watch the service, the risks and the contract, and check again when any of them changes | Relationship owner | Reports, and an updated register |
| 7. Exit | Move the work, get the data back or destroyed, and shut off access | Relationship owner | Proof that it’s done, and what was learnt |

- **Size it:** [Approvals](approvals.md) says which path a buy takes. The short path skips the tender, the middle one takes two or three quotes, and a material service provider always takes the full path.
- **Criteria first:** the weights are set before anyone reads an answer, and scorers declare any conflict of interest.
- **Exit starts early:** the plan is written before the contract is signed, and tested while the service runs ([STD-042.2](../standards/std-042-supplier-risk.md)).

## Worked example

The three solutions each compared two bought products with building their own agents, on 24 December 2026. They show step 1, and a light version of step 3.

| Solution | Result | Where |
| --- | --- | --- |
| aml-agents | One product may fit, so build or buy is still open | [buy-before-build.md](https://github.com/euginevd/aml-agents/blob/main/docs/buy-before-build.md) |
| travel-claims | Neither fits, though one comes close | [buy-before-build.md](https://github.com/euginevd/travel-claims/blob/main/docs/buy-before-build.md) |
| health-assist | One product may fit | Its own repo, which is private, so there’s no link |

These were read from the vendors’ public pages. No tender was run, no vendor was contacted and nothing was signed. Steps 2 and 4 to 7 have no example.

## Where it comes from

Checked online on 24 December 2026.

- **The rule:** [CPS 230](https://www.apra.gov.au/standards/cps-230), APRA’s operational risk standard, asks for due diligence, a proper selection process, a risk assessment, a written agreement, monitoring and an orderly exit. It also asks for the internal audit review. It doesn’t say there has to be a tender.
- **The stages:** [US bank regulators](https://www.federalreserve.gov/frrs/guidance/interagency-guidance-on-third-party-relationships.htm) name five: planning, due diligence and selection, contract negotiation, ongoing monitoring and termination. The seven here are the same run, with the picking part split up.
- **The tender:** the [Reserve Bank of Australia’s own RFP rules](https://www.rba.gov.au/procurement/request-for-proposal-process-conditions/process-conditions.html) have set criteria, a shortlist, presentations and conflict of interest checks, and say the cheapest won’t always win.

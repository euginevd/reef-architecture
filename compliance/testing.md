# Testing and evidence

## 5. Testing

How the group knows its controls work, and how often each one is tested over a year. No full year has been run yet, and the last column stays blank until each test has a result.

| What | How it’s tested | How often | Who tests | Last result, and next due |
| --- | --- | --- | --- | --- |
| Guardrails | Tests, including an insecure sample each one must catch | Every change | The pipeline |  |
| Live settings | Each cloud’s own security service, and a check for changes made outside the pipeline | Weekly | Platform team |  |
| Settings outside the clouds | Servers, laptops, network devices and bought services compared with the approved settings ([STD-054.3](../standards/std-054-secure-settings.md)) | Monthly | Each one’s owner, with security operations checking a sample |  |
| Exceptions, sign-offs and reviews | The health check lists any that are late ([Assurance 6](../docs/assurance.md#6-health-check)) | Monthly | Enterprise architect |  |
| People’s access | Managers review it | Every quarter | Managers |  |
| Recovery | Dated tests | Twice a year for Critical, yearly for the rest | Each app’s team |  |
| Recovery after ransomware | One critical system restored somewhere clean, from a locked copy | Yearly | Platform team, with the system’s owner |  |
| Microsoft 365, ServiceNow and GitHub backups | One of each restored | Yearly | Platform team |  |
| AI agents | Evaluated and red-teamed | Before release | Each app’s team, then model risk |  |
| AI systems in use | A fresh look by the model risk committee | Every six months if rated High, yearly if not | Model risk |  |
| Kill switch | Used for real, in test | Yearly, and after a major change | Platform team |  |
| Incident response plans | A practice incident | Yearly | CISO, with each company |  |
| Alert rules | Each one is set off on purpose ([Monitoring](../platforms/monitoring.md)) | Twice a year | Security operations |  |
| Continuity plans | A severe event that could really happen | Yearly | Each company, with internal audit checking the plan and the test |  |
| Exit plans for critical workloads | Rehearsed | Yearly | Each app’s team |  |
| Suppliers’ controls | Their own independent reports, and a test of our own for the critical ones | Yearly | Each supplier’s owner, then risk |  |
| Data centres, offices and branches | Someone tries to get in who shouldn’t, and the visitor records are checked | Yearly | Internal audit |  |
| Checks on new staff | A sample of joiners, to see each check was done before they started | Yearly | Internal audit |  |
| Interfaces between companies | Reviewed for whether they’re still needed | Yearly | The interface’s owner |  |
| Security controls, design and operation | An independent specialist tests a sample | Yearly | Someone who didn’t build them. Internal audit reviews the result, suppliers’ controls included |  |
| Anything customers can reach | A penetration test, where a specialist tries to break in | Before a new one goes live, then yearly | An outside tester |  |
| Staff, on spotting an attack | Security training, with practice phishing emails ([POL-005.7](../policies/pol-005-acceptable-use.md)) | On joining, then yearly. Practice emails run in between | CISO’s team, with the head of people |  |
| This plan, the policies and the risk approach | Reviewed | Yearly | Internal audit |  |

A test that fails goes to the control’s owner. If it can’t be fixed in time, the board hears about it, and APRA may need to ([Compliance 3](deadlines.md#3-deadlines)).

## 6. Evidence

What an auditor would ask for, and where it lives. This repo points to evidence and doesn’t copy it.

| Evidence | Where |
| --- | --- |
| Policies, standards and their history | This repo, with every version in Git |
| Which guardrail meets which clause | [The control matrix](https://github.com/euginevd/landing-zones/blob/main/docs/standards/control-matrix.md) in landing-zones |
| Guardrail and recovery tests | landing-zones |
| Each agent’s evaluations, red team results and release records | Each solution’s repo |
| Signed designs | arch-desk |
| Access reviews, changes, incidents and assets | ServiceNow and SailPoint |
| Logs | The locked archive, for seven years |

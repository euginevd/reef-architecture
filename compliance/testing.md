# Testing and evidence

## 5. Testing

How the group knows its controls work, and how often each one is tested over a year. No full year has been run yet.

| What | How it’s tested | How often | Who tests |
| --- | --- | --- | --- |
| Guardrails | Tests, including an insecure sample each one must catch | Every change | The pipeline |
| Live settings | Each cloud’s own security service, and a check for changes made outside the pipeline | Weekly | Platform team |
| Exceptions, sign-offs and reviews | The health check lists any that are late ([Assurance 6](../docs/assurance.md#6-health-check)) | Monthly | Enterprise architect |
| People’s access | Managers review it | Every quarter | Managers |
| Recovery | Dated tests | Twice a year for Critical, yearly for the rest | Each app’s team |
| Recovery after ransomware | One critical system restored somewhere clean, from a locked copy | Yearly | Platform team, with the system’s owner |
| AI agents | Evaluated and red-teamed | Before release | Each app’s team, then model risk |
| Kill switch | Used for real, in test | Yearly, and after a major change | Platform team |
| Incident response plans | A practice incident | Yearly | CISO, with each company |
| Continuity plans | A severe event that could really happen | Yearly | Each company |
| Exit plans for critical workloads | Rehearsed | Yearly | Each app’s team |
| Interfaces between companies | Reviewed for whether they’re still needed | Yearly | The interface’s owner |
| Security controls, design and operation | An independent specialist tests a sample | Yearly | Someone who didn’t build them |
| Anything customers can reach | A penetration test, where a specialist tries to break in | Before a new one goes live, then yearly | An outside tester |
| Staff, on spotting an attack | Security training, with practice phishing emails ([POL-005.7](../policies/pol-005-acceptable-use.md)) | On joining, then yearly. Practice emails run in between | CISO’s team, with the head of people |
| This plan, the policies and the risk approach | Reviewed | Yearly | Internal audit |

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

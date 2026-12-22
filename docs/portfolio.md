# Portfolio

Every platform and solution in the group, with its own doc and repo. This repo says what’s true for all of them; theirs hold the detail.

*A platform is shared, and other work runs on it. A solution does one job for one company. A project is the piece of work that builds or changes either.*

## 1. Register

| Name | Type | Company | What it does | Status | Doc | Repo |
| --- | --- | --- | --- | --- | --- | --- |
| landing-zones | Platform | Group | The shared cloud foundation, on AWS, Azure and Google Cloud | Code only, never applied | [landing-zones](https://claude.ai/artifact/TwWnHKKDefmpStFa1xnZZ1) | [Repo](https://github.com/euginevd/landing-zones) |
| aml-agents | Solution | Reef Bank | Agents that triage money laundering alerts, with an analyst deciding each one | Prod is code only | [aml-agents](https://claude.ai/artifact/Fb4zjDzhUVSXagVvRY1TP2) | [Repo](https://github.com/euginevd/aml-agents) |
| travel-claims | Solution | UnderCover | Agents that assess travel claims, with code paying small ones | AWS is code only; runs locally | [travel-claims](https://claude.ai/artifact/YWBhRuiXXaULYKVZiWBqaP) | [Repo](https://github.com/euginevd/travel-claims) |
| health-assist | Solution | Health Assist | Agents that answer members and assess health claims | Blueprint, with no business case yet. Runs locally | [health-assist](https://claude.ai/artifact/9PmUSCd4PTgq8BbdZEk3Lm) | Private |
| arch-desk | Solution | Group | Agents that review designs against the group’s rules, with a named architect signing each decision | Reviews AI agents before go-live. Design reviews are planned | [arch-desk](https://claude.ai/artifact/YYEEVSVYDqPtZwpaLnCQXT) | Private |

## 2. Adding one

1. Name the capability it serves ([Business 1](business.md#1-capabilities)) and the company that owns it. A new solution doesn’t need a new company.
2. Check it against the principles, the standards and the ten requirements.
3. Take it through the approvals in [Context 3](context.md#3-organisation).
4. If it lands on the platform, start from the platform’s team template.
5. Write its own doc with the same tabs, holding only its own detail and pointing to the group docs for the rest. Then add it to the register.

## 3. Ideas

One for now. Like arch-desk, it’s a group function, and not a tenant of the platform.

- **Staff knowledge assistant:** answers staff questions from group policies and procedures.

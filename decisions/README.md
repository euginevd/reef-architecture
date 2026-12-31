# Decisions

The group’s own choices, and why. Each platform and solution keeps its own in its own doc.

## Records

Twenty-three decisions in force and one example, grouped by subject. [DEC-01](dec-01-bank-answers.md) is the example, and stays a draft.

| Group | Number | Decision | Status |
| --- | --- | --- | --- |
| Security | [DEC-05](dec-05-outsiders.md) | Companies are outsiders to each other | Accepted |
|  | [DEC-16](dec-16-business-led.md) | Business-led security | Accepted |
|  | [DEC-20](dec-20-own-keys.md) | The group holds its own keys | Accepted |
|  | [DEC-21](dec-21-logs.md) | Logs kept for seven years | Accepted |
|  | [DEC-23](dec-23-risk-levels.md) | Risk levels, not scores | Accepted |
|  | [DEC-24](dec-24-iso-27001.md) | No ISO 27001 certification | Accepted |
|  | [DEC-31](dec-31-own-soc.md) | Security watched in-house by day | Accepted |
|  | [DEC-34](dec-34-customer-signin.md) | Customers sign in with Amazon Cognito | Accepted |
| Risk | [DEC-35](dec-35-risk-appetite.md) | The risk appetite is agreed | Accepted |
|  | [DEC-36](dec-36-2027-plan.md) | The 2027 plan is agreed | Accepted |
| Integration | [DEC-01](dec-01-bank-answers.md) | The bank answers yes or no | Draft, example only |
|  | [DEC-26](dec-26-api-gateway.md) | One API gateway for the whole group | Accepted |
|  | [DEC-27](dec-27-core-banking.md) | Core banking replaced step by step | Accepted |
| Data | [DEC-28](dec-28-data-warehouse.md) | The data warehouse moves to the new platform | Accepted |
| AI | [DEC-06](dec-06-ai-models.md) | AI models denied by default | Accepted |
|  | [DEC-11](dec-11-arch-desk.md) | arch-desk reviews designs | Accepted |
|  | [DEC-29](dec-29-first-agents.md) | AI agents start with two uses | Accepted |
| Resilience | [DEC-30](dec-30-own-centres.md) | Core banking and payments stay put for now | Accepted |
| Delivery | [DEC-04](dec-04-landing-zone.md) | One landing zone | Accepted |
|  | [DEC-18](dec-18-rules-here.md) | Rules here, builds elsewhere | Accepted |
|  | [DEC-19](dec-19-pipeline-only.md) | Only the pipeline makes changes | Accepted |
|  | [DEC-25](dec-25-master-copy.md) | One master copy | Accepted |
|  | [DEC-33](dec-33-aws-reasons.md) | AWS is the main cloud | Accepted |
|  | [DEC-37](dec-37-agents-merge.md) | Agents can merge their own work in three repos | Accepted |

An accepted record’s choice is never edited. A new decision replaces it. On 24 December 2026 some records that belonged together were joined, and each one kept its words and its number.

Thirteen more are [closed](closed.md): seven joined another, one was replaced and five ended.

## Tools

What each area uses is in [Technology 1](../docs/technology.md#1-tools). Each has an architecture decision record (ADR), a short file that says what was chosen and why. Most of the records are in the [landing-zones repo](https://github.com/euginevd/landing-zones/tree/main/docs/decisions), so they’re linked here and not copied. The three Amazon tools come from decisions above.

| Decision | Why | Record |
| --- | --- | --- |
| Palo Alto firewalls | The group keeps one rule set | [0037](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0037-ngfw.md) |
| Illumio for older servers | One policy across on-premises and cloud | [0038](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0038-segmentation.md) |
| Wiz, with each cloud’s own services kept on | One ranked view of risk | [0039](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0039-cnapp.md) |
| Microsoft Sentinel for security logs | Connects to all three clouds | [0040](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0040-siem.md) |
| Palo Alto Cortex XDR on servers | Same vendor as the firewalls | [0041](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0041-edr.md) |
| Qualys for vulnerabilities | Auditors expect a patch report | [0042](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0042-vulnerabilities.md) |
| SailPoint for access reviews | Regular, evidenced reviews | [0044](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0044-iga.md) |
| Thales Luna and CipherTrust for keys | We hold the root keys | [0046](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0046-hsm.md) |
| Venafi for certificates | Expired ones often cause outages | [0047](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0047-certificates.md) |
| Commvault, plus each cloud’s own backup | One locked copy across clouds and data centres | [0048](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0048-backup.md) |
| JFrog Artifactory as the registry | One trusted source for every dependency | [0050](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0050-registry.md) |
| GitHub Advanced Security | Built into GitHub | [0051](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0051-code-scanning.md) |
| GitHub Copilot, and Claude Code on Claude Enterprise, with Bedrock for payments and data that stays in Australia | One place to manage accounts, settings and usage. Copilot’s data can leave Australia, and so can code on Claude Enterprise ([GEX-12](../risk/exceptions.md#gex-12), [GEX-23](../risk/exceptions.md#gex-23)) | [0086](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0086-coding-agents.md) |
| Datadog for monitoring | One view of health across clouds | [0053](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0053-observability.md) |
| Apptio Cloudability for cost | One view, split by tag | [0054](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0054-finops.md) |
| Agent inventory in ServiceNow | Every agent has an owner | [0056](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0056-agent-inventory.md) |
| A dated plan for post-quantum cryptography | Old algorithms retire by 2030 | [0057](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0057-post-quantum.md) |
| CyberArk for privileged access and secrets, replacing BeyondTrust and HashiCorp Vault | One vendor and one trail | [0061](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0061-pam.md), [0062](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0062-secrets.md) |
| Cloudflare in front of all three clouds | One rule set for every public app | [0063](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0063-waf-ddos.md) |
| Amazon API Gateway for every API | It’s built into the main cloud | [DEC-26](dec-26-api-gateway.md) |
| Amazon EventBridge for events | It’s built into the main cloud, with nothing to run | [DEC-33](dec-33-aws-reasons.md) |
| Amazon Cognito for customer sign-in | It’s built into the main cloud, and travel-claims already uses it. Staff stay on Microsoft Entra ID | [DEC-34](dec-34-customer-signin.md). The bank waits for its sign-in test |
| Microsoft Purview for data loss prevention | Built into what staff already use | [0064](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0064-dlp.md) |
| ServiceNow for requests, changes, assets and risk | One record links an app to its owner and risks | [0065](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0065-itsm.md) |

## Records in other repos

Every repo that keeps decisions uses this one format, so they all read the same way. This page is its home, and each of the other repos has a copy of the blank form as `template.md`.

- **File name:** Three digits and the topic in a word or two, such as `004-identity.md`. A repo whose decisions aren’t consolidated yet keeps four digits until they are.
- **Title:** The same topic, such as “004. Identity”.
- **Status:** One word, then the date: Proposed, Accepted, Superseded or Withdrawn. Merging a record accepts it. Proposed is only for one merged before the choice is settled, and Withdrawn is for one dropped with nothing in its place.
- **Context:** What’s forcing a choice, in two or three lines.
- **Risks:** The business risk it deals with, in a line or two.
- **Decision:** What was chosen.
- **Rationale:** Why it won.
- **Alternatives:** What wasn’t picked, and why. Left out if there was nothing else to pick.
- **Implications:** What follows, and what risk is left.
- **Review:** What would make you look at it again.

Rationale and Implications are the words the TOGAF Standard uses for architecture principles. The Risks heading ties a choice to a business risk, as SABSA does.

- **Length:** one page.
- **Tables:** only to compare several things on the same few points, with short entries. Use bullets when a cell needs more than about a dozen words, or most rows would say the same.
- **One place:** a decision holds everything about its topic, and other pages link to it.
- **Replaced:** the old record is marked Superseded, links to the new one and moves to an `archive/` folder. It keeps its number.
- **Numbers:** they go up by one, with no gaps left on purpose, and are never used again. The one exception is when a repo consolidates its decisions, and numbers them once more from 001.
- **Older records:** they use the same headings and keep their names. One leaves out a heading it never had an answer for, and nobody makes one up.

This repo’s own records are the group’s, and someone signs them. They use the same headings, under the five lines below instead of a status. A project’s choice that the review board signs uses the [decision record](../templates/decision-record.md) form. Its parts are the same under plainer names: Why now is Context, Reasons is Rationale, Options is Alternatives and What follows is Implications and Review. It has no Risks part.

## The five lines

Decisions, reviews, exceptions and sign-offs all start with the same five lines, so anyone can see where one stands without reading the rest.

| Line | What goes there |
| --- | --- |
| Number | One that’s never used again, even after the record is replaced |
| Owner | The person or team that keeps it true |
| Status | Draft, accepted, replaced or ended |
| Signed by | Who signed, and when. The review board’s chair signs decisions, reviews and exceptions to a principle. The rule’s owner signs any other exception ([Risk 5](../risk/exceptions.md#5-exceptions)). The risk owner signs a sign-off ([Risk 3](../risk/strategy.md#3-levels)) |
| Good until | A date within 12 months for an exception or a sign-off. A review lasts until the design changes, and a decision until a new one replaces it |

A record is a draft until the right person signs it, and a draft approves nothing. In a repo, a person merging the pull request is the signature, or a choice they made that the “Signed by” line names. Git keeps every version. An AI agent can write a draft, and can’t sign one.

# Decisions

The group’s own choices, and why. Each platform and solution keeps its own in its own doc.

## Records

Eugine’s choices of 21 to 24 December 2026. [DEC-01](dec-01-the-bank-answers-yes-or-no.md) is an example, and stays a draft.

| Number | Decision | Status |
| --- | --- | --- |
| [DEC-01](dec-01-the-bank-answers-yes-or-no.md) | The bank answers yes or no | Draft, example only |
| [DEC-02](dec-02-one-fictional-group.md) | One fictional group | Accepted |
| [DEC-03](dec-03-three-companies.md) | Three companies | Accepted |
| [DEC-04](dec-04-one-landing-zone.md) | One landing zone | Accepted |
| [DEC-05](dec-05-companies-are-outsiders-to-each-other.md) | Companies are outsiders to each other | Accepted |
| [DEC-06](dec-06-ai-models-denied-by-default.md) | AI models denied by default | Accepted |
| [DEC-07](dec-07-group-facts-live-here.md) | Group facts live here | Accepted |
| [DEC-08](dec-08-no-glossary.md) | No glossary | Accepted |
| [DEC-09](dec-09-repo-name-and-folders.md) | Repo name and folders | Accepted |
| [DEC-10](dec-10-start-from-the-team-template.md) | Start from the team template | Accepted |
| [DEC-11](dec-11-arch-desk-reviews-designs.md) | arch-desk reviews designs | Accepted |
| [DEC-12](dec-12-irap-doesnt-apply.md) | IRAP doesn’t apply | Accepted |
| [DEC-13](dec-13-very-low-appetite-for-sharing-customer-data.md) | Very low appetite for sharing customer data | Accepted |
| [DEC-14](dec-14-methods-named-only-as-sources.md) | Methods named only as sources | Accepted |
| [DEC-15](dec-15-common-architecture-names.md) | Common architecture names | Accepted |
| [DEC-16](dec-16-business-led-security.md) | Business-led security | Accepted |
| [DEC-17](dec-17-seven-attributes.md) | Seven attributes | Accepted |
| [DEC-18](dec-18-rules-here-builds-elsewhere.md) | Rules here, builds elsewhere | Accepted |
| [DEC-19](dec-19-only-the-pipeline-makes-changes.md) | Only the pipeline makes changes | Accepted |
| [DEC-20](dec-20-the-group-holds-its-own-keys.md) | The group holds its own keys | Accepted |
| [DEC-21](dec-21-logs-kept-for-seven-years.md) | Logs kept for seven years | Accepted |
| [DEC-22](dec-22-old-cryptography-gone-by-2030.md) | Old cryptography gone by 2030 | Accepted |
| [DEC-23](dec-23-risk-levels-not-scores.md) | Risk levels, not scores | Accepted |
| [DEC-24](dec-24-no-iso-27001-certification.md) | No ISO 27001 certification | Accepted |
| [DEC-25](dec-25-one-master-copy.md) | One master copy | Accepted |

[DEC-16](dec-16-business-led-security.md) to [DEC-24](dec-24-no-iso-27001-certification.md) are the choices behind the group’s security design.

These parts are *proposed*: the numbers, the file names, the owners, how long each one is good for, and any reason marked that way in its record.

The maturity ratings, data owners, assumption owners and RACI split are proposals until each company agrees to them ([Business 1.1](../docs/business.md#11-maturity), [Data 5](../docs/data.md#5-data-owners), [Context 4.1](../docs/context.md#41-assumptions) and [Roles 3](../docs/roles.md#3-raci)).

An accepted record is never edited. A new decision replaces it.

## Tools

What each area uses is in [Technology 1](../docs/technology.md#1-tools). Each has an architecture decision record (ADR), a short file that says what was chosen and why. The records are in the [landing-zones repo](https://github.com/euginevd/landing-zones/tree/main/docs/decisions), so they’re linked here and not copied.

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
| GitHub Copilot, and Claude Code through Bedrock in Sydney | Code stays in Australia with a trail | [0052](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0052-coding-agents.md) |
| Datadog for monitoring | One view of health across clouds | [0053](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0053-observability.md) |
| Apptio Cloudability for cost | One view, split by tag | [0054](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0054-finops.md) |
| Agent inventory in ServiceNow | Every agent has an owner | [0056](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0056-agent-inventory.md) |
| A dated plan for post-quantum cryptography | Old algorithms retire by 2030 | [0057](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0057-post-quantum.md) |
| CyberArk for privileged access and secrets, replacing BeyondTrust and HashiCorp Vault | One vendor and one trail | [0061](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0061-pam.md), [0062](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0062-secrets.md) |
| Cloudflare in front of all three clouds | One rule set for every public app | [0063](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0063-waf-ddos.md) |
| Microsoft Purview for data loss prevention | Built into what staff already use | [0064](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0064-dlp.md) |
| ServiceNow for requests, changes, assets and risk | One record links an app to its owner and risks | [0065](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0065-itsm.md) |

## The five lines

Decisions, reviews, exceptions and sign-offs all start with the same five lines, so anyone can see where one stands without reading the rest.

| Line | What goes there |
| --- | --- |
| Number | One that’s never used again, even after the record is replaced |
| Owner | The person or team that keeps it true |
| Status | Draft, accepted, replaced or ended |
| Signed by | Who signed, and when. The review board’s chair signs decisions, reviews and exceptions to a principle. Platform and security sign exceptions to a security rule. The risk owner signs a sign-off ([Risk 3](../risk/strategy.md#3-levels)) |
| Good until | A date within 12 months for an exception or a sign-off. A review lasts until the design changes, and a decision until a new one replaces it |

A record is a draft until the right person signs it, and a draft approves nothing. In a repo, a person merging the pull request is the signature, and Git keeps every version. An AI agent can write a draft, and can’t sign one.

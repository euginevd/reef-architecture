# Decisions

The group’s own choices, and why. Each platform and solution keeps its own in its own doc.

## Records

Eugine’s choices of 21 to 23 December 2026. DEC-01 is an example, and stays a draft.

| Number | Decision | Status |
| --- | --- | --- |
| DEC-01 | The bank answers yes or no | Draft, example only |
| DEC-02 | One fictional group | Accepted |
| DEC-03 | Three companies | Accepted |
| DEC-04 | One landing zone | Accepted |
| DEC-05 | Companies are outsiders to each other | Accepted |
| DEC-06 | AI models denied by default | Accepted |
| DEC-07 | Group facts live here | Accepted |
| DEC-08 | No glossary | Accepted |
| DEC-09 | Repo name and folders | Accepted |
| DEC-10 | Start from the team template | Accepted |
| DEC-11 | arch-desk reviews designs | Accepted |
| DEC-12 | IRAP doesn’t apply | Accepted |
| DEC-13 | Very low appetite for sharing customer data | Accepted |
| DEC-14 | Methods named only as sources | Accepted |
| DEC-15 | Common architecture names | Accepted |
| DEC-16 | Business-led security | Accepted |
| DEC-17 | Seven attributes | Accepted |
| DEC-18 | Rules here, builds elsewhere | Accepted |
| DEC-19 | Only the pipeline makes changes | Accepted |
| DEC-20 | The group holds its own keys | Accepted |
| DEC-21 | Logs kept for seven years | Accepted |
| DEC-22 | Old cryptography gone by 2030 | Accepted |
| DEC-23 | Risk levels, not scores | Accepted |
| DEC-24 | No ISO 27001 certification | Accepted |

DEC-16 to DEC-24 are the choices behind the group’s security design.

These parts are *proposed*: the numbers, the file names, the owners, how long each one is good for, and any reason marked that way in its record.

The maturity ratings, data owners, assumption owners and RACI split are proposals until each company agrees to them (Business 1.1, Data 5, Context 4.1 and Roles 3).

An accepted record is never edited. A new decision replaces it.

## Tools

What each area uses is in Technology 1. Each has an architecture decision record (ADR), a short file that says what was chosen and why. The records are in the [landing-zones repo](https://github.com/euginevd/landing-zones/tree/main/docs/decisions), so they’re linked here and not copied.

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
| Signed by | Who signed, and when. The review board’s chair signs decisions, reviews and exceptions to a principle. Platform and security sign exceptions to a security rule. The risk owner signs a sign-off (Assurance 8) |
| Good until | A date within 12 months for an exception or a sign-off. A review lasts until the design changes, and a decision until a new one replaces it |

A record is a draft until the right person signs it, and a draft approves nothing. In a repo, a person merging the pull request is the signature, and Git keeps every version. An AI agent can write a draft, and can’t sign one.

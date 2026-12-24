# Platforms

Shared services that every project gets, so no team builds its own.

![A team asks once, then builds on what’s already there](../docs/images/platform-loop.svg)

They sit on the landing zone: one safe foundation in three clouds that any team can put an app on. Amazon Web Services carries most of it ([DEC-33](../decisions/dec-33-aws-reasons.md)), then Azure and Google Cloud, with private links to the data centres. From one request file a project gets its own accounts, network, keys, logging, backup and budget. The code is in [landing-zones](https://github.com/euginevd/landing-zones). None of it runs in a live cloud yet.

| Group | Platform | What it gives a project | Owner |
| --- | --- | --- | --- |
| Security | [Identity](identity.md) | Sign-in, and access that ends when the job does | CISO |
|  | [Keys](keys.md) | Its own keys and certificates | CISO |
|  | [Network](network.md) | One checked way in and one way out | Head of cloud |
|  | [Monitoring](monitoring.md) | Alerts, and people who act on them | CISO, and head of cloud for health |
| Integration | [Integration](integration.md) | An API gateway and a stream of events. Not built yet | Head of cloud |
| Data | [Data](data.md) | A safe place for reports. Not used yet | Head of cloud |
| AI | [AI](ai.md) | Approved models, a tool gateway and a kill switch | Head of cloud |
| Resilience | [Backup](backup.md) | A copy nobody can delete | Head of cloud |
| Delivery | [Delivery](delivery.md) | One path from code to production | Head of cloud |
|  | [Operations](operations.md) | The list of systems, changes and costs | Chief information officer |

**What’s real today:** tools such as Entra ID, CyberArk and Sentinel are in use for staff and the data centres. Their set-up in the clouds is code only.

*CISO is the chief information security officer.*

**Not in [systems/](../systems/README.md):** the tools behind these pages, such as CyberArk and Sentinel, because no one company owns them. Treat each as Restricted if it holds customer data, keys or logs, and Confidential if not. Identity, keys, network and backup are Critical, because the rest can’t come back without them. The others are Important, apart from integration, which takes the tier of what’s behind it. They’re checked first, with the [live systems](../compliance/baseline.md).

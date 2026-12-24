# Service providers

## 7. Service providers

The group’s material service providers, from its baseline ([Technology 4](../docs/technology.md#4-baseline)). APRA gets this register every year. How a supplier gets onto it, and off it, is in the [third-party lifecycle](../docs/third-party-lifecycle.md).

| ID | Provider | What it does | Operations that rely on it | Who’s behind it | Owner | Last assessed | Exit plan tested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="sup-01"></a>SUP-01 | Amazon Web Services | Runs most of the cloud, and the approved Claude models | [OPS-06](critical-operations.md#ops-06), [OPS-07](critical-operations.md#ops-07) | Anthropic, for the models | Head of cloud |  |  |
| <a id="sup-02"></a>SUP-02 | Microsoft | Staff sign-in, Microsoft 365, security monitoring, GitHub and Azure | [OPS-07](critical-operations.md#ops-07), and sign-in for the rest | OpenAI, for the models | Head of cloud |  |  |
| <a id="sup-03"></a>SUP-03 | Google | Google Cloud, and one approved model | [OPS-07](critical-operations.md#ops-07) |  | Head of cloud |  |  |
| <a id="sup-04"></a>SUP-04 | ServiceNow | Requests, changes, assets and risk records | [OPS-07](critical-operations.md#ops-07) |  | Chief information officer |  |  |
| <a id="sup-05"></a>SUP-05 | Each company’s core system vendor | Core banking, payments, the policy system, and Health Assist’s member and claims systems. One vendor could supply both of those | [OPS-01](critical-operations.md#ops-01) to [OPS-06](critical-operations.md#ops-06) |  | Each company’s chief executive |  |  |

**To assess next** (*proposed*): Cloudflare, because every public app sits behind it, Palo Alto Networks, because every firewall is theirs, and UnderCover’s underwriter, because it carries the insurance.

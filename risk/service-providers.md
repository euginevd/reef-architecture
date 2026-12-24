# Service providers

## 7. Service providers

The group’s material service providers, from its baseline ([Technology 4](../docs/technology.md#4-baseline)). APRA gets this register every year. How a supplier gets onto it, and off it, is in the [third-party lifecycle](../docs/suppliers.md).

| ID | Provider | What it does | Operations that rely on it | Who’s behind it | Owner | Last assessed | Exit plan tested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="sup-01"></a>SUP-01 | Amazon Web Services | Runs most of the cloud, and the approved Claude models | [OPS-06](critical-operations.md#ops-06), [OPS-07](critical-operations.md#ops-07) | Anthropic, for the models | Head of cloud |  |  |
| <a id="sup-02"></a>SUP-02 | Microsoft | Staff sign-in, Microsoft 365, security monitoring, GitHub and Azure | [OPS-07](critical-operations.md#ops-07), and sign-in for the rest | OpenAI, for the models | Head of cloud |  |  |
| <a id="sup-03"></a>SUP-03 | Google | Google Cloud, and one approved model | [OPS-07](critical-operations.md#ops-07) |  | Head of cloud |  |  |
| <a id="sup-04"></a>SUP-04 | ServiceNow | Requests, changes, assets and risk records | [OPS-07](critical-operations.md#ops-07) |  | Chief information officer |  |  |
| <a id="sup-05"></a>SUP-05 | Each company’s core system vendor | Core banking, payments, the policy system, and Health Assist’s member and claims systems. One vendor could supply both of those | [OPS-01](critical-operations.md#ops-01) to [OPS-06](critical-operations.md#ops-06) |  | Each company’s chief executive |  |  |
| <a id="sup-06"></a>SUP-06 | Cloudflare | Sits in front of every public app | [OPS-01](critical-operations.md#ops-01), [OPS-02](critical-operations.md#ops-02), [OPS-06](critical-operations.md#ops-06) |  | Head of cloud |  |  |
| <a id="sup-07"></a>SUP-07 | Palo Alto Networks | Every firewall, and attack detection on servers and laptops | [OPS-01](critical-operations.md#ops-01) to [OPS-07](critical-operations.md#ops-07) |  | Head of cloud |  |  |
| <a id="sup-08"></a>SUP-08 | UnderCover’s underwriter | Carries the insurance, and decides claims too big for UnderCover | [OPS-06](critical-operations.md#ops-06) |  | UnderCover’s chief executive |  |  |

No provider has been assessed and no exit plan has been tested, so the last two columns are blank. **To assess next:** the contact centre’s supplier, because three operations need it. Nobody has named one yet.

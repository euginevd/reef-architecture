# Service providers

## 7. Service providers

The group’s material service providers, from its baseline ([Technology 4](../docs/technology.md#4-baseline)). APRA gets this register every year. How a supplier gets onto it, and off it, is in the [third-party lifecycle](../docs/suppliers.md).

| ID | Provider | What it does | Operations that rely on it | Who’s behind it | Owner | Last assessed | Exit plan tested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="sup-01"></a>SUP-01 | Amazon Web Services | Runs most of the cloud, and the Claude models | [OPS-06](critical-operations.md#ops-06), [OPS-07](critical-operations.md#ops-07) | Anthropic, for the models | Head of cloud |  |  |
| <a id="sup-02"></a>SUP-02 | Microsoft | Staff sign-in, Microsoft 365, security monitoring, GitHub and Azure | [OPS-07](critical-operations.md#ops-07), and sign-in for the rest | OpenAI, for the models | Head of cloud |  |  |
| <a id="sup-03"></a>SUP-03 | Google | Google Cloud, and one AI model | [OPS-07](critical-operations.md#ops-07) |  | Head of cloud |  |  |
| <a id="sup-04"></a>SUP-04 | ServiceNow | Requests, changes, assets and risk records | [OPS-07](critical-operations.md#ops-07) |  | Chief information officer |  |  |
| <a id="sup-05"></a>SUP-05 | Each company’s core system vendor | Core banking, payments, customer records, financial crime systems, the policy system, and Health Assist’s member and claims systems and its app. One vendor could supply more than one | [OPS-01](critical-operations.md#ops-01) to [OPS-06](critical-operations.md#ops-06) |  | Each company’s chief executive |  |  |
| <a id="sup-06"></a>SUP-06 | Cloudflare | Sits in front of every public app | [OPS-01](critical-operations.md#ops-01), [OPS-02](critical-operations.md#ops-02), [OPS-06](critical-operations.md#ops-06) |  | Head of cloud |  |  |
| <a id="sup-07"></a>SUP-07 | Palo Alto Networks | Every firewall, and attack detection on servers and laptops | [OPS-01](critical-operations.md#ops-01) to [OPS-07](critical-operations.md#ops-07) |  | Head of cloud |  |  |
| <a id="sup-08"></a>SUP-08 | UnderCover’s underwriter | Carries the insurance, and decides claims too big for UnderCover | [OPS-06](critical-operations.md#ops-06) |  | UnderCover’s chief executive |  |  |
| <a id="sup-09"></a>SUP-09 | Services Australia | Runs ECLIPSE, the hub for hospitals and Medicare | [OPS-04](critical-operations.md#ops-04) |  | Health Assist’s chief executive |  |  |
| <a id="sup-10"></a>SUP-10 | The card processor and the payment networks | Carry the bank’s card and account payments. Not named yet | [OPS-01](critical-operations.md#ops-01) |  | Head of payments |  |  |
| <a id="sup-11"></a>SUP-11 | The contact centre’s supplier | Phones and chat for all three companies. Not named yet | [OPS-03](critical-operations.md#ops-03), [OPS-05](critical-operations.md#ops-05), [OPS-06](critical-operations.md#ops-06) |  | Chief information officer |  |  |
| <a id="sup-12"></a>SUP-12 | Digital banking’s vendor | The bank’s app and website. Not named yet | [OPS-01](critical-operations.md#ops-01), [OPS-02](critical-operations.md#ops-02) |  | Head of customer operations |  |  |
| <a id="sup-13"></a>SUP-13 | Thales | The key modules that lock Restricted data | [OPS-01](critical-operations.md#ops-01) to [OPS-03](critical-operations.md#ops-03), [OPS-06](critical-operations.md#ops-06) and [OPS-07](critical-operations.md#ops-07) |  | CISO |  |  |
| <a id="sup-14"></a>SUP-14 | Commvault | Backups, and the clean copy after an attack | [OPS-01](critical-operations.md#ops-01) to [OPS-03](critical-operations.md#ops-03), [OPS-06](critical-operations.md#ops-06) and [OPS-07](critical-operations.md#ops-07) |  | Head of cloud |  |  |

No provider has been assessed and no exit plan has been tested, so the last two columns are blank ([GEX-06](exceptions.md#gex-06)).

**How much rides on one supplier:** Microsoft holds sign-in, email, code and security monitoring, and Amazon Web Services runs most of the cloud. The group risk committee looks at both ([POL-006.6](../policies/pol-006-service-providers.md)).

**The order to assess them:** Amazon Web Services, Microsoft, the bank’s core system vendor, the card processor and payment networks, the contact centre’s supplier, then the rest.

**Looked at, and left off:**

| Supplier | Why it isn’t material |
| --- | --- |
| CyberArk | Not settled. The emergency accounts work without it, and nobody has checked whether payments or core banking fetch passwords from it. That’s due by 31 March 2027 |
| SailPoint | If it stops, access stays as it is, and managers ask by hand |
| Venafi, Illumio, JFrog and Apptio | Certificates, network rules and running apps carry on if they stop, and only changes wait |
| Wiz, Qualys and Datadog | They find problems. Nothing a customer uses stops without them |
| Finance and people system vendors | No critical operation relies on them within its tolerance |

**Named by CPS 230:** paragraph 50 counts these as material unless the company can justify leaving them out. Each company’s chief executive settles the unknown ones by 31 March 2027.

| Service | For | Here |
| --- | --- | --- |
| Credit assessment | Reef Bank | The credit bureau. Not on the register yet, and nobody has said which one |
| Funding and liquidity, and mortgage brokers | Reef Bank | Nobody has said whether the bank uses a supplier |
| Underwriting, claims, insurance brokers and reinsurance | Health Assist | Claims are in [SUP-05](#sup-05). Nobody has said about the rest |
| Risk management and internal audit | All | Done by the group’s own teams |
| Core technology | All | [SUP-01](#sup-01) to [SUP-07](#sup-07), and [SUP-12](#sup-12) to [SUP-14](#sup-14) |

The night-time security monitoring provider joins once it’s picked ([the 2027 plan](../compliance/plan.md)). The business impact analysis for each operation can change any of these.

*CISO is the chief information security officer.*

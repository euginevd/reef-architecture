# Service providers

## 7. Service providers

The group’s material service providers, from its baseline ([Technology 4](../docs/technology.md#4-baseline)). APRA gets this register every year. How a supplier gets onto it, and off it, is in the [third-party lifecycle](../docs/suppliers.md).

| ID | Provider | What it does | Operations that rely on it | Owner |
| --- | --- | --- | --- | --- |
| <a id="sup-01"></a>SUP-01 | Amazon Web Services | Will run most of the cloud, and the Claude models. Today’s use isn’t counted yet | [OPS-06](critical-operations.md#ops-06), [OPS-07](critical-operations.md#ops-07) | Head of cloud |
| <a id="sup-02"></a>SUP-02 | Microsoft | Staff sign-in, Microsoft 365, security monitoring, GitHub and Azure | [OPS-07](critical-operations.md#ops-07), and sign-in for the rest | Head of cloud |
| <a id="sup-03"></a>SUP-03 | Google | Google Cloud, and one AI model | [OPS-07](critical-operations.md#ops-07) | Head of cloud |
| <a id="sup-04"></a>SUP-04 | ServiceNow | Requests, changes, assets and risk records | [OPS-07](critical-operations.md#ops-07) | Chief information officer |
| <a id="sup-05"></a>SUP-05 | Core banking’s vendor | Accounts and deposits. Not named yet | [OPS-01](critical-operations.md#ops-01), [OPS-02](critical-operations.md#ops-02) | Head of banking operations |
| <a id="sup-06"></a>SUP-06 | Cloudflare | Sits in front of every public app | [OPS-01](critical-operations.md#ops-01), [OPS-02](critical-operations.md#ops-02), [OPS-05](critical-operations.md#ops-05), [OPS-06](critical-operations.md#ops-06) | Head of cloud |
| <a id="sup-07"></a>SUP-07 | Palo Alto Networks | Every firewall, and attack detection on servers and laptops | [OPS-01](critical-operations.md#ops-01) to [OPS-07](critical-operations.md#ops-07) | Head of cloud |
| <a id="sup-08"></a>SUP-08 | UnderCover’s underwriter | Carries the insurance, and decides claims too big for UnderCover | [OPS-06](critical-operations.md#ops-06) | UnderCover’s chief executive |
| <a id="sup-09"></a>SUP-09 | Services Australia | Runs ECLIPSE, the hub for hospitals and Medicare | [OPS-04](critical-operations.md#ops-04) | Health Assist’s chief executive |
| <a id="sup-10"></a>SUP-10 | The card processor | The bank’s card payments. Not named yet | [OPS-01](critical-operations.md#ops-01) | Head of payments |
| <a id="sup-11"></a>SUP-11 | The contact centre’s supplier | Phones and chat for all three companies. Not named yet | [OPS-03](critical-operations.md#ops-03), [OPS-05](critical-operations.md#ops-05), [OPS-06](critical-operations.md#ops-06) | Chief information officer |
| <a id="sup-12"></a>SUP-12 | Digital banking’s vendor | The bank’s app and website. Not named yet | [OPS-01](critical-operations.md#ops-01), [OPS-02](critical-operations.md#ops-02) | Head of customer operations |
| <a id="sup-13"></a>SUP-13 | Thales | The key modules that lock Restricted data | [OPS-01](critical-operations.md#ops-01) to [OPS-03](critical-operations.md#ops-03), [OPS-06](critical-operations.md#ops-06) and [OPS-07](critical-operations.md#ops-07) | CISO |
| <a id="sup-14"></a>SUP-14 | Commvault | Backups, and the clean copy after an attack | [OPS-01](critical-operations.md#ops-01) to [OPS-03](critical-operations.md#ops-03), [OPS-06](critical-operations.md#ops-06) and [OPS-07](critical-operations.md#ops-07) | Head of cloud |
| <a id="sup-15"></a>SUP-15 | Payments and cards’ vendor | The system behind every payment. Not named yet | [OPS-01](critical-operations.md#ops-01) | Head of payments |
| <a id="sup-16"></a>SUP-16 | The payment networks | Carry payments between banks. Not listed one by one yet | [OPS-01](critical-operations.md#ops-01) | Head of payments |
| <a id="sup-17"></a>SUP-17 | Customer records’ vendor | The bank’s customer details. Not named yet | [OPS-03](critical-operations.md#ops-03) | Head of customer operations |
| <a id="sup-18"></a>SUP-18 | Financial crime systems’ vendor | Checks each payment before it goes. Not named yet | [OPS-01](critical-operations.md#ops-01) | Head of financial crime |
| <a id="sup-19"></a>SUP-19 | Policy system’s vendor | UnderCover’s policies. Not named yet | [OPS-06](critical-operations.md#ops-06) | Head of policy operations |
| <a id="sup-20"></a>SUP-20 | Member system’s vendor | Health Assist’s members and cover. Not named yet | [OPS-04](critical-operations.md#ops-04), [OPS-05](critical-operations.md#ops-05) | Head of member services |
| <a id="sup-21"></a>SUP-21 | Health claims system’s vendor | Health Assist’s claims. Not named yet | [OPS-04](critical-operations.md#ops-04) | Head of health claims |
| <a id="sup-22"></a>SUP-22 | Member app’s vendor | Health Assist’s app. Not named yet | [OPS-05](critical-operations.md#ops-05) | Head of member services |
| <a id="sup-23"></a>SUP-23 | The group’s own technology teams | The shared platform, sign-in and security, for all three companies | [OPS-07](critical-operations.md#ops-07), and the rest through it | Chief information officer |
| <a id="sup-24"></a>SUP-24 | The group’s own risk and internal audit teams | Risk management and internal audit, for the bank and the health fund | None directly. CPS 230 names both services | Chief risk officer, and the head of internal audit for audit |

<details>
<summary><b>Who’s behind each one, and its last assessment and exit test</b></summary>

| Provider | Who’s behind it | Last assessed | Exit plan tested |
| --- | --- | --- | --- |
| [Amazon Web Services](#sup-01) | Anthropic, for the models |  |  |
| [Microsoft](#sup-02) | OpenAI, for the models |  |  |
| [Google](#sup-03) | It owns Wiz |  |  |
| [ServiceNow](#sup-04) |  |  |  |
| [Core banking’s vendor](#sup-05) |  |  |  |
| [Cloudflare](#sup-06) |  |  |  |
| [Palo Alto Networks](#sup-07) | It owns CyberArk, which owns Venafi |  |  |
| [UnderCover’s underwriter](#sup-08) |  |  |  |
| [Services Australia](#sup-09) |  |  |  |
| [The card processor](#sup-10) |  |  |  |
| [The contact centre’s supplier](#sup-11) |  |  |  |
| [Digital banking’s vendor](#sup-12) |  |  |  |
| [Thales](#sup-13) |  |  |  |
| [Commvault](#sup-14) |  |  |  |
| [Payments and cards’ vendor](#sup-15) |  |  |  |
| [The payment networks](#sup-16) |  |  |  |
| [Customer records’ vendor](#sup-17) |  |  |  |
| [Financial crime systems’ vendor](#sup-18) |  |  |  |
| [Policy system’s vendor](#sup-19) |  |  |  |
| [Member system’s vendor](#sup-20) |  |  |  |
| [Health claims system’s vendor](#sup-21) |  |  |  |
| [Member app’s vendor](#sup-22) |  |  |  |
| [The group’s own technology teams](#sup-23) | The suppliers above |  |  |
| [The group’s own risk and internal audit teams](#sup-24) |  |  |  |

</details>

One vendor could turn out to supply more than one system. No provider has been assessed and no exit plan has been tested, so those two columns are blank ([GEX-06](exceptions.md#gex-06)).

**The group’s own teams count too.** CPS 230 treats a related company as a service provider, so [SUP-23](#sup-23) and [SUP-24](#sup-24) each need a written agreement with the bank and the health fund. Neither has one recorded. The group risk committee signs SUP-24’s assessment, because the chief risk officer owns it, and the audit committee signs the audit part.

**How much rides on one supplier:** Microsoft holds sign-in, email, code and security monitoring. Palo Alto Networks holds the firewalls, attack detection, admin passwords and certificates, since it [bought CyberArk](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-cyberark-to-secure-the-ai-era) in February 2026. Amazon Web Services will run most of the cloud. The group risk committee looks at all three ([POL-006.6](../policies/pol-006-service-providers.md)).

**The order to assess them:** Amazon Web Services, Microsoft, CyberArk (under [SUP-07](#sup-07), its owner), then the vendors of core banking and payments, and the card processor. The rest follow.

**Looked at, and left off:**

| Supplier | Why it isn’t material |
| --- | --- |
| CyberArk | Not settled. The emergency accounts work without it, and nobody has checked whether payments or core banking fetch passwords from it. That’s due by 31 May 2027 |
| SailPoint | If it stops, access stays as it is, and managers ask by hand |
| Venafi, Illumio, JFrog and Apptio | Certificates, network rules and running apps carry on if they stop, and only changes wait |
| Wiz, Qualys and Datadog | They find problems. Nothing a customer uses stops without them |
| The payment company UnderCover and Health Assist use | Not settled. Nobody has said which one it is, or whether claims are paid through it ([Card data](../designs/cards.md)). That’s due by 31 May 2027 |
| Phone and network carriers | Not settled. Branches, payments and the link between the data centres need one, and nobody has named any. That’s due by 31 May 2027 |
| Finance and people system vendors | No critical operation relies on them within its tolerance |

**Named by CPS 230:** its section on material service providers counts these as material unless the company can justify leaving them out. Each company’s chief executive settles the unknown ones by 31 May 2027.

| Service | For | Here |
| --- | --- | --- |
| Credit assessment | Reef Bank | The credit bureau. Not on the register yet, and nobody has said which one |
| Funding and liquidity, and mortgage brokers | Reef Bank | Nobody has said whether the bank uses a supplier |
| Underwriting, claims, insurance brokers and reinsurance | Health Assist | Claims are in [SUP-21](#sup-21). Nobody has said about the rest |
| Risk management and internal audit | All | [SUP-24](#sup-24) |
| Core technology | All | [SUP-01](#sup-01) to [SUP-07](#sup-07), [SUP-12](#sup-12) to [SUP-15](#sup-15), and [SUP-17](#sup-17) to [SUP-23](#sup-23) |

The night-time security monitoring provider joins once it’s picked ([the 2027 plan](../compliance/plan.md)). The business impact analysis for each operation can change any of these.

*CISO is the chief information security officer.*

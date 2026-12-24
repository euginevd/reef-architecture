# Risk strategy

How the group finds risk, decides how much it can live with and keeps track of it. The policy behind it is [POL-010](../policies/pol-010-risk-management.md).

ServiceNow holds the day-to-day records ([STD-026.2](../standards/std-026-agent-ownership.md), [STD-046.1](../standards/std-046-application-register.md)). These registers are the group view that a board or a regulator would ask for.

## 1. Strategy

Each company runs its own risk, inside limits the group sets. Three lines keep each other honest ([Context 3](../docs/context.md#3-organisation)):

| Line | Who | What they do |
| --- | --- | --- |
| First | The companies, technology and the platform team | Own the risk and run the controls |
| Second | The chief risk officer, governance, risk and compliance (GRC), and model risk | Set the rules, challenge the first line and report to the risk committee |
| Third | Internal audit | Checks both, and reports to the audit committee |

Every risk goes round the same seven steps ([the picture](README.md)):

1. **Set the limit:** the board says how much risk the group will take ([Risk 2](appetite.md#2-appetite)).
2. **Find it:** anyone can, at any time. The usual ones are at design, after an incident, when a law changes and at the yearly review.
3. **Own it and rate it:** one named business owner rates it before controls, then after them ([section 3](#3-levels)).
4. **Challenge it:** the risk team questions the rating, then it goes on [the register](risks.md).
5. **Treat it:** the owner fixes it, avoids it, shares it with an insurer or a supplier, or has it accepted at the right level with an end date.
6. **Watch it:** the health check runs every month ([Assurance 6](../docs/assurance.md#6-health-check)), and the risk committee gets [a report](board-report.md) every quarter.
7. **Check it all works:** internal audit does, every year.

- **Deeper review:** someone independent does one at least every three years, on top of internal audit’s yearly look. APRA’s risk management standard, CPS 220, asks for both.
- **Approved:** the group board approves this strategy and the appetite in [Risk 2](appetite.md#2-appetite). Neither has been approved, because the group is made up.

## 3. Levels

The level depends on how much harm the risk could do to customers, money or services. A bigger risk needs a more senior person to accept it. Inherent risk is the level before any controls, and residual risk is what’s left once they work. The residual one is what gets accepted. Eugine agreed to these four levels on 24 December 2026, as this repo’s owner. No board has approved them.

| Level | Customers harmed | Money lost | Critical operation down | Who accepts it |
| --- | --- | --- | --- | --- |
| Low | Fewer than 100 | Under A$100,000 | No | The system owner |
| Medium | Up to 10,000 | Up to A$5 million | Inside its tolerance | The business owner, with an end date |
| High | Up to 100,000 | Up to A$50 million | Past its tolerance | The company’s chief executive, with a fix under way. The group chief executive, if it’s the group’s |
| Too high | More than 100,000 | More than A$50 million | Past its tolerance, with no way to work by hand | Nobody below the board. It’s fixed or stopped, unless the company’s board agrees to a dated plan. The group board, if it’s the group’s |

- **The worst one counts:** a risk takes the highest level that fits any column.
- **A broken limit:** a risk on [the register](risks.md) is also Too high while its own limit in [Risk 2](appetite.md#2-appetite) is broken. A broken rule’s exception is rated by the harm it could do, and one rated Too high goes to a board like any other risk.
- **Likely within a year:** it goes up a level, and the register says so.
- **End date:** nobody accepts a risk for more than 12 months at a time.
- **Always too high:** sharing customer data without a lawful reason and approval.
- **More than one company:** each one the risk touches accepts its own share.
- **The board:** each company’s board sets its appetite and stays answerable, whoever accepts the risk. Accepting one never cancels a legal duty.

### 3.1 Sign-off

The design review passes the design ([Assurance 4](../docs/assurance.md#4-design-reviews)). An owner then accepts the residual risk, for 12 months at most, at the level above. Going live is a separate yes, from the change advisory board ([Context 3](../docs/context.md#3-organisation)).

*Example only. Nobody has signed this, and the tests haven’t been run.*

| Part | Account check |
| --- | --- |
| Number | SIGN-01 |
| Owner | The bank’s system owner |
| Status | Draft |
| Residual risk | Someone uses the check to guess which account numbers are real |
| Level | Low. A guess can only get a yes or no, and never money, a balance or access |
| What’s in place | Consent, a limit on tries, and logs on both sides. All designed, and none built or tested |
| Signed by | Nobody yet. The bank’s system owner signs it once the tests pass |
| Good until | 12 months from the signature |
| Comes back early if | It handles new data, another company connects, the design changes, an attack gets through or a test fails |

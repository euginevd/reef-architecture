# Risk strategy

How the group finds risk, decides how much it can live with and keeps track of it. The levels, who accepts each one and the exception rules were already agreed. The registers, their IDs and their owners are *proposed*. A blank means nobody has settled it, and it stays blank until someone does.

ServiceNow holds the day-to-day records ([STD-027](../standards/std-027-agent-inventory.md), [STD-046](../standards/std-046-application-register.md)). These registers are the group view that a board or a regulator would ask for.

## 1. Strategy

Each company runs its own risk, inside limits the group sets. Three lines keep each other honest ([Context 3](../docs/context.md#3-organisation)):

| Line | Who | What they do |
| --- | --- | --- |
| First | The companies, technology and the platform team | Own the risk and run the controls |
| Second | The chief risk officer, governance, risk and compliance (GRC), and model risk | Set the rules, challenge the first line and report to the risk committee |
| Third | Internal audit | Checks both, and reports to the audit committee |

Every risk goes through the same five steps:

1. **Find:** at design, after an incident, when a law changes and at the yearly review.
2. **Rate:** at its level before controls, then after them ([section 3](#3-levels)).
3. **Treat:** fix it, avoid it, share it with an insurer or a supplier, or accept it.
4. **Accept:** by the person at that level, with an end date.
5. **Watch:** in the monthly health check ([Assurance 6](../docs/assurance.md#6-health-check)), with a report to the group risk committee every quarter.

- **Reviewed:** internal audit looks at the whole approach every year, and someone independent does a deeper review at least every three years. APRA’s risk management standard, CPS 220, asks for both.
- **Approved:** the group board approves this strategy and the appetite in [Risk 2](appetite.md#2-appetite). Neither has been approved, because the group is made up.

## 3. Levels

The level depends on how much harm the risk could do to customers, services or money. A bigger risk needs a more senior person to accept it. Inherent risk is the level before any controls, and residual risk is what’s left once they work. The residual one is what gets accepted.

| Level | Harm | Who accepts it |
| --- | --- | --- |
| Low | Minor | The system owner |
| Medium | Serious | The business owner, with an end date |
| High | Severe | The company’s chief executive, with a fix under way |
| Too high | Past the risk appetite ([Risk 2](appetite.md#2-appetite)) | Nobody. The design changes |

- **Likely within a year:** it goes up a level.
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

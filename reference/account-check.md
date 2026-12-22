# Account check

With the customer’s consent, UnderCover asks Reef Bank whether their account is valid, and the bank says yes or no. It’s designed, and no repo has it yet.

![One company asks a small question and gets a small answer](../docs/images/reference-approved-interface.svg)

- **Use it for:** checking a customer’s bank account with another company in the group.
- **Used by:** UnderCover, which asks, and Reef Bank, which answers.
- **Blueprint:** there isn’t one yet. It follows the [approved interface](approved-interface.md).

## Design

| Part | Design |
| --- | --- |
| Purpose | UnderCover confirms a customer’s bank account before it sends money there. travel-claims pays to a PayID, so it doesn’t use this check |
| Consent | The customer agrees each time, and UnderCover sends the record of it. Anyone who says no can prove the account another way |
| What UnderCover sends | The account number, the name on it and the consent record. Nothing about the trip, a claim or anyone’s health |
| What the bank answers | Yes if the account is open and in that name, and no if it isn’t. It gives no reason, balance or other detail, and a suspicious matter report never changes the answer |
| Who can ask | UnderCover’s own identity and nobody else’s, through the platform’s hub and firewall |
| Limit on tries | Three a day for each customer, and a daily cap for UnderCover as a whole. Past either one, the bank refuses and security gets an alert |
| Logs | Both companies record who asked, when, the consent and the answer, with the account number masked |
| Owner | Reef Bank, with a named system owner and a yearly review |
| Recovery tier | Standard. If the check is down, UnderCover’s staff confirm the account by hand |

## Expected test results

These are the expected test results. None of the tests has been run:

- **Another company asks:** refused.
- **No consent:** refused.
- **Too many tries:** refused.
- **Everything in order:** yes or no, and nothing else.

Refused means no answer at all, so nobody can mistake it for a no. The example records for this check are in [DEC-01](../decisions/dec-01-the-bank-answers-yes-or-no.md), [Assurance 4.1](../docs/assurance.md#41-example-review) and [Assurance 5](../docs/assurance.md#5-sign-off).

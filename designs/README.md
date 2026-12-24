# Designs

A design shows how one system or service is really put together, using the rules and [blueprints](../blueprints/README.md) above it.

None of these designs has been built, tested or approved. Nobody has agreed to them either, apart from what a law or a scheme asks for. Some cover systems that are in use today, and the page says so.

![A design is approved twice, then kept up to date](../docs/images/design-loop.svg)

## The thirteen designs here

| Design | What it shows | Owner |
| --- | --- | --- |
| [Account check](account-check.md) | Lets UnderCover ask Reef Bank whether a bank account is valid | Reef Bank’s system owner |
| [Back office](office.md) | The finance and people systems, and how someone joins, moves and leaves | Head of finance, and head of people |
| [Card data](cards.md) | Where card numbers are allowed to be | Reef Bank’s head of payments |
| [Customer channels](channels.md) | How customers reach each company and sign in | Each system’s business owner |
| [Hospitals and Medicare](hospitals.md) | How Health Assist deals with hospitals | Health Assist’s head of health claims |
| [Laptops and phones](devices.md) | What each kind of device can reach | CISO |
| [Lending](lending.md) | How someone applies for a loan, and how the bank decides | Reef Bank’s head of lending |
| [Moving the data warehouse](warehouse.md) | How the bank’s reports get to the data platform | Reef Bank’s head of data |
| [Open banking](sharing.md) | How a customer shares their data with another company | Reef Bank’s head of customer operations |
| [Replacing core banking](core-banking.md) | How the bank’s biggest old system goes, one product at a time | Reef Bank’s head of banking operations |
| [Replacing Payments and cards](payments.md) | How the bank’s payments move, one kind at a time | Reef Bank’s head of payments |
| [Scams](scams.md) | How the bank stops a scam payment, or gets it back | Reef Bank’s head of financial crime |
| [UnderCover and its underwriter](underwriter.md) | What goes between the seller and the insurer | UnderCover’s head of claims operations |

*CISO is the chief information security officer. The systems these pages cover can still be in use, and [each one’s file](../systems/README.md) says so. The designs themselves aren’t built.*

## Designs with their own repo

| Solution | What it does | Owner | Where its design is |
| --- | --- | --- | --- |
| [aml-agents](../systems/aml-agents.md) | Triages money laundering alerts, with an analyst deciding each one | Reef Bank’s head of financial crime | [Its repo](https://github.com/euginevd/aml-agents) |
| [travel-claims](../systems/travel-claims.md) | Assesses travel claims, with code paying small ones | UnderCover’s head of claims operations | [Its repo](https://github.com/euginevd/travel-claims) |
| [health-assist](../systems/health-assist.md) | Answers members and assesses health claims | Health Assist’s head of member services | A private repo, so this links to its file here |

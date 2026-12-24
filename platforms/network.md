# Network

How traffic gets in, out and around, and where it’s checked. **Owner:** head of cloud. **Run by:** the network team.

| Tool | What it does | Where it reaches |
| --- | --- | --- |
| Palo Alto firewalls | Check traffic between networks, and on the way out to the internet. One set of rules for everything | The data centres and all three clouds |
| Cloudflare | Sits in front of every public app and stops attacks and bots | Everything the public can reach |
| Illumio | Limits which older servers can talk to each other, so trouble can’t spread | Older servers, in the data centres and the clouds |

- **A project gets:** its own network, private links to shared services, and one way in and one way out.
- **Rules:** [STD-009](../standards/std-009-company-isolation.md) and [STD-019](../standards/std-019-private.md).
- **Detail:** [spec/network](https://github.com/euginevd/landing-zones/blob/main/docs/spec/network.md) in landing-zones, and [Technology 6](../docs/technology.md#6-network) for the group picture. For Cloudflare there’s only a decision, [0063](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0063-waf-ddos.md), and no design.
- **Not designed yet:** the network in offices and the bank’s branches, and Cloudflare’s own set-up. Nobody has said whether the bank runs cash machines. [The 2027 plan](../compliance/plan.md) has a date for each.

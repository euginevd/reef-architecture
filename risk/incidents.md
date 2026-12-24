# Incidents

What to do when something goes wrong, whether it’s an attack, a data breach or an outage. The policy is [POL-007](../policies/pol-007-incident-response.md) and the rule is [STD-040](../standards/std-040-incident-response.md). The platform’s own steps are in the [landing-zones runbook](https://github.com/euginevd/landing-zones/blob/main/docs/runbooks/incident-response.md).

## First hour

1. **Report it.** Anyone can. An alert from Microsoft Sentinel does it by itself ([Monitoring](../platforms/monitoring.md)).
2. **Pick the level** below. If in doubt, go one higher.
3. **Name the lead.** One person runs it, and can shut things down without asking.
4. **Contain it, then copy the evidence** to a separate account. Don’t rebuild anything yet.
5. **Start the clock.** Write down when the group first knew, because the regulators’ deadlines run from then.
6. **Open one record in ServiceNow.** Every step and time goes there, or on paper if it’s down.

## Levels

| Level | What it looks like | Picked up within | Who leads | Who’s told straight away |
| --- | --- | --- | --- | --- |
| Critical | Any [Critical operation](critical-operations.md) is down, ransomware is spreading, many customers’ data is out, an admin account for sign-in, CyberArk, backup or a cloud is stolen, or an AI agent has acted wrongly on many customers | 15 minutes | CISO for an attack or a breach. Chief information officer for an outage | Group chief executive, the company’s chief executive and the chief risk officer. The privacy officer too, if personal information is involved |
| High | One important system is down, one customer’s Restricted data went to the wrong place, or any other admin account is stolen | 1 hour | Head of security operations, or head of cloud | CISO, the company’s risk team, and the privacy officer if personal information is involved |
| Medium | Malware on one laptop, or a fault people can work around | The same day | Whoever is on shift | The system’s owner |
| Low | A phishing email nobody opened | 2 working days | Whoever is on shift | Nobody |

- **If the lead is away:** the enterprise security architect stands in for the CISO, and the head of cloud for the chief information officer. An outage caused by an attack is the CISO’s.
- **Nights and weekends:** the managed provider rings the person on call, who picks the level and wakes the lead. Until one is picked, critical alerts go straight to that person’s phone ([the 2027 plan](../compliance/plan.md)).
- **Customers and media:** the company’s chief executive approves what’s said. Its contact centre and branches get the same words first.
- **Someone outside finds a hole:** every public website says how to report it, and security operations answers. None has been checked for that yet.
- **Outside help:** forensic and legal firms are signed up ahead of time. None has been picked yet.
- **If email and Teams can’t be trusted:** the lead uses phones and a paper contact list, kept with the emergency account keys.

## Is it material?

The CISO, or the chief information officer for an outage, decides with the company’s risk team, within four hours, and writes down why. The chief risk officer settles it if they disagree. Treat it as material if any of these is true:

- a critical operation stopped, or could have ([Risk 6](critical-operations.md#ops-01))
- Restricted data about many customers was seen, lost or changed by someone who shouldn’t have had it, or one person could be seriously harmed
- customers lost money, or could
- another regulator has to be told
- the news could move the share price. The group chief executive hears straight away, and decides what the market is told

Then send each notice in [Compliance 3](../compliance/deadlines.md#3-deadlines). A first notice can say what isn’t known yet.

## Ransomware

1. **Isolate:** cut the affected machines and network off, and leave them switched on.
2. **Protect the backups:** check the locked copies are safe, and stop anything that could delete the rest.
3. **Lock out:** reset admin accounts, and turn off any sign-in the attacker used.
4. **Work by hand:** each company starts its continuity plan.
5. **Don’t pay or reply.** Only the group board decides, with legal advice on whether paying would break sanctions law ([POL-007.6](../policies/pol-007-incident-response.md)).
6. **Tell the regulators:** the cyber incident itself, and any payment within 72 hours.
7. **Restore somewhere clean,** from a copy made before the attacker got in ([Backup](../platforms/backup.md)). Scan it first, then bring systems back in the order of their tiers.

## A supplier’s breach

1. **Cut access:** turn off the supplier’s sign-ins, keys and links until they’re known to be safe.
2. **Get the facts:** what happened, when, whose data, and who else is behind it. The contract should say they tell the group within 24 hours.
3. **Work out whose data it was.** The group still has its own notices to send, whatever the supplier does.
4. **Watch for what follows,** such as phishing or sign-ins that use what was stolen.
5. **Decide whether to stay.** A serious breach means a fresh [supplier assessment](../templates/supplier.md), and maybe the exit plan.

## An AI agent goes wrong

1. **Stop it** with the kill switch ([STD-035](../standards/std-035-kill-switch.md)). Staff carry on by hand.
2. **Find everyone it touched.** Its trace shows each case, tool and answer.
3. **Put it right:** a person decides those cases again, and customers who lost out are told and paid back.
4. **Before it restarts,** the model risk committee agrees, with the test that would have caught it.

## A data breach

The privacy officer decides whether serious harm is likely, within 30 days. If it is, the privacy regulator and the people affected are told as soon as practicable, in plain words: what happened, what was taken and what to do now.

## Review

Every critical or high incident is reviewed within five working days. The lead writes it. The chief risk officer signs a critical one and any outage, and the CISO signs the rest.

1. **What happened?** A timeline, from the first sign to the all-clear.
2. **Who did it hurt?** Customers, staff and money.
3. **Who was told?** Each notice, with when it was due and when it went.
4. **Why did it happen?** The causes, and not who to blame.
5. **What worked,** and what got in the way?
6. **What gets fixed?** Each fix has an owner and a date.
7. **Which rules change?** Any policy, standard, risk or plan this shows is wrong.

No incident has been run with this page, and no practice has been held.

*CISO is the chief information security officer.*

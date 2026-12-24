# GEX-05

- **Number:** GEX-05
- **Owner:** Head of cloud
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 23 December 2027, if it’s signed
- **Project:** aml-agents, travel-claims and health-assist
- **Company:** Reef Bank, UnderCover and Health Assist

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[PRI-008](../../principles/pri-008-failure.md): “every critical service has a tested fallback”, inside its recovery tier. All three are Important, so that’s four hours.

## Why

They use AWS services that Melbourne doesn’t have yet, so a standby there couldn’t run the agents.

## Risk

If all of Sydney is lost, the agents are down until it’s back or they’re restored without the missing services. That could take longer than four hours. **Medium,** because staff can do the work by hand.

## In the meantime

- Backups are copied to Melbourne, in code only.
- Analysts and claims handlers already make every decision that matters, and can carry on without the agents.
- None of the three is live.

## End date

23 December 2027. The owner checks what AWS offers in Melbourne every quarter, and turns on the Melbourne standby once it’s enough. That’s one line in each app’s request ([decision 0071](https://github.com/euginevd/landing-zones/blob/main/docs/decisions/0071-important-tier.md)).

## Who agreed

Nobody yet. The architecture review board approves it, and each company’s business owner accepts what’s left.

## What’s left

Medium: slower work for customers during a rare event.

## Comes back early if

AWS adds what’s missing in Melbourne, an app moves up a tier, or a test shows staff can’t keep up by hand.

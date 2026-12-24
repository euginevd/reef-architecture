# GEX-10

- **Number:** GEX-10
- **Owner:** Head of cloud
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** the first app goes live, or 23 December 2027 if that’s sooner
- **Project:** landing-zones
- **Company:** Every company

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[STD-038.2](../../standards/std-038-immutable-logging.md): “all security alerts meet in one place, where the security team works”.

## Why

Alerts from AWS and Microsoft Defender aren’t connected to Microsoft Sentinel yet ([Assurance 10](../../docs/assurance.md#10-foundations)).

## Risk

An attack shows up in a place nobody is watching. **Low** while nothing is live, and **High** on the day something is.

## In the meantime

- Nothing runs on the landing zone yet.
- The connection has to be working before the first app goes live.

## End date

The day the first app goes live, or 23 December 2027 if that’s sooner.

## Who agreed

Nobody yet. The chief information security officer approves it, and each company’s chief executive accepts what’s left.

## What’s left

None once it’s connected, and tested with a real alert.

## Comes back early if

Any account starts holding customer data.

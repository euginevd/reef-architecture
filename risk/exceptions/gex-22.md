# GEX-22

- **Number:** GEX-22
- **Owner:** Enterprise security architect
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 30 April 2027, if it’s signed
- **Project:** Every server, laptop, network device and bought service
- **Company:** Every company

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[STD-054.1](../../standards/std-054-secure-settings.md): each one “starts from approved secure settings”.

## Why

The standard named its benchmark on 24 December 2026, and nobody has approved the settings yet.

## Risk

A default nobody changed lets an attacker in. **High.**

## In the meantime

- On the platform, landing-zones checks cloud settings in code. None of it is live.
- Nobody has checked the settings on live systems ([GEX-21](../exceptions.md#gex-21) covers finding their holes).

## End date

30 April 2027. The owner writes down the settings for each kind and asks the CISO to approve them. The [live system checks](../../compliance/baseline.md) then compare each one.

## Who agreed

Nobody yet. The CISO approves it, and the group chief executive accepts what’s left.

## What’s left

Medium once they’re approved, and Low once each system matches.

## Comes back early if

An attack uses a setting nobody changed.

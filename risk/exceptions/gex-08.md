# GEX-08

- **Number:** GEX-08
- **Owner:** Chief information security officer
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 23 December 2027, if it’s signed
- **Project:** Staff laptops and phones
- **Company:** Every company

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[STD-018.2](../../standards/std-018-trusted-access.md): “only a device the group manages, or a protected work app on someone’s own phone, reaches work systems”.

## Why

The group has no tool that manages devices. Microsoft Intune is only proposed, and it costs money.

## Risk

A lost, old or infected device reaches customer data. **High.**

## In the meantime

- Staff sign in with a passkey, which a fake site can’t steal. Not checked.
- Cortex XDR is the tool for watching laptops. Nobody has checked how many have it.

## End date

23 December 2027. The CISO asks for the money by 28 February. Admins and staff on Critical systems come first, by 30 June, and everyone by 30 November ([the design](../../designs/devices.md)).

## Who agreed

Nobody yet. The chief information security officer owns this rule and the fix, so the group risk committee approves it, and each company’s chief executive accepts what’s left.

## What’s left

High until devices are checked at sign-in.

## Comes back early if

A lost device leads to a breach, or the group picks a tool.

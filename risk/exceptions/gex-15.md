# GEX-15

- **Number:** GEX-15
- **Owner:** Head of cloud
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 30 September 2027, if it’s signed
- **Project:** Every bought service
- **Company:** Every company

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[STD-041](../../standards/std-041-immutable-backups.md): backups are locked, with a clean copy of critical ones that ransomware can’t reach.

## Why

The design for Microsoft 365, ServiceNow and GitHub isn’t switched on. Nobody has asked the other suppliers for a copy the group can hold.

## Risk

Someone deletes the group’s records, or a supplier loses them, and there’s no other copy. **Too high:** Health Assist’s records cover about 300,000 members.

## In the meantime

- Each supplier backs up its own service. Nobody has asked for proof.
- The contracts and settings haven’t been checked.
- A daily copy could still lose a day of Health Assist’s claims, and [OPS-04](../critical-operations.md#ops-04) allows four hours. Its board accepts that or pays for more.

## End date

30 September 2027. Microsoft 365, ServiceNow and GitHub are switched on by 30 June, and the [live system checks](../../compliance/baseline.md) ask the other suppliers.

## Who agreed

Nobody yet. The CISO approves it, and each company’s board agrees to the plan, because it’s Too high.

## What’s left

Too high until a copy is restored, and Medium after that.

## Comes back early if

A supplier has an outage or loses data, or a contract comes up for renewal.

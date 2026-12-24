# GEX-17

- **Number:** GEX-17
- **Owner:** Chief information officer
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 30 September 2027, if it’s signed
- **Project:** Every live system
- **Company:** Every company

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[PRI-008](../../principles/pri-008-failure.md): every critical service has a tested fallback, with a dated test that meets its recovery tier.

## Why

No test is recorded for any live system. The bank’s Critical systems run on one data centre with the other on standby, so nobody knows if they can be back in 15 minutes.

## Risk

Sydney’s data centre is lost, and payments are down for longer than the four hours allowed. **Too high:** the bank has about 2 million customers.

## In the meantime

- There is a second data centre in Melbourne.
- Staff can make urgent payments by hand ([OPS-01](../critical-operations.md#ops-01)).

## End date

30 September 2027. Payments and core banking are tested by 30 June, and the rest after them. A system that misses its tier gets a fix, or its owner asks for a different tier.

## Who agreed

Nobody yet. The group risk committee approves it, because the owner’s staff sit on the review board. Each company’s board agrees to the plan, because it’s Too high.

## What’s left

Too high until payments and core banking are tested, and Medium once each test meets its tier.

## Comes back early if

A real outage, or a test that fails.

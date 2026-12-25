# GEX-13

- **Number:** GEX-13
- **Owner:** Enterprise architect
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 30 April 2027, if it’s signed
- **Project:** arch-desk
- **Company:** Group

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[PRI-001](../../principles/pri-001-secure.md): new work goes on the landing zone, with every guardrail on.

## Why

It’s being built in its own containers, because the landing zone isn’t running yet.

## Risk

It holds Confidential designs, and none of the platform’s guardrails protect it. **Medium.**

## In the meantime

- It isn’t in use yet.
- It holds no customer data.

## End date

30 April 2027. The landing zone is due on by 31 March. arch-desk moves to it when the build starts in April, before anyone relies on it, or its owner writes down the data or speed rule that keeps it off.

## Who agreed

Nobody yet. The architecture review board approves it, with the enterprise security architect in the chair because the enterprise architect owns it. The business owner accepts what’s left.

## What’s left

Low once it moves.

## Comes back early if

Someone signs a real design in it, or it starts holding customer data.

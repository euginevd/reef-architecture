# GEX-18

- **Number:** GEX-18
- **Owner:** Head of cloud
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 30 September 2027, if it’s signed
- **Project:** Admin work on servers, clouds and sign-in
- **Company:** Group

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[STD-014.4](../../standards/std-014-read-only.md): admin work is done from a separate, locked-down machine.

## Why

The rule is new, from ASD’s Essentials, and nobody has bought or set up the machines.

## Risk

One bad email on an admin’s laptop gives an attacker the keys to everything. **High.**

## In the meantime

- Admins go through CyberArk, which records what they do.
- Sign-in needs a passkey.
- Cortex XDR watches their laptops.

## End date

30 September 2027. Admins of Entra ID, CyberArk and backups go first, by 30 June.

## Who agreed

Nobody yet. The CISO approves it, and the chief information officer accepts what’s left.

## What’s left

Low once the machines are in use.

## Comes back early if

An admin’s laptop is attacked or lost.

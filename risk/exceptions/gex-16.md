# GEX-16

- **Number:** GEX-16
- **Owner:** Head of cloud
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 30 June 2027, if it’s signed
- **Project:** BeyondTrust and HashiCorp Vault
- **Company:** Group

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[STD-052](../../standards/std-052-switch-off.md): “the old one has an owner and a switch-off date before the new one goes live”.

## Why

CyberArk was picked to replace both, and nobody set the date.

## Risk

An old store of admin passwords that nobody watches is an easy way in. **High.**

## In the meantime

- Nothing new goes on either one ([Technology 7](../../docs/technology.md#7-status)).
- The live check of CyberArk also looks for what still uses them, by 28 February 2027.

## End date

30 June 2027. The head of cloud sets the date by 31 March, moves what’s left to CyberArk and switches both off.

## Who agreed

Nobody yet. The architecture review board approves it, and the chief information officer accepts what’s left.

## What’s left

Low once they’re off.

## Comes back early if

Either one is attacked, or has a hole with no fix.

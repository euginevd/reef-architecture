# DEC-37: Agents can merge their own work in three repos

- **Number:** DEC-37
- **Owner:** Enterprise architect
- **Status:** Accepted
- **Signed by:** Eugine, by asking for it on 24 December 2026. A coding agent wrote this record. None of the people named below has signed
- **Good until:** 23 December 2027

## We chose

A coding agent can merge its own pull request in this repo, aml-agents and travel-claims, once every check passes. [STD-022.3](../standards/std-022-change-control.md) stays the rule everywhere else, and [GEX-01](../risk/exceptions.md#gex-01) has the risk and what lowers it.

## Why

This is a demo that shows how things work, so Eugine decided it as the repo’s owner.

## In real production

The chief information security officer signs the exception first, or refuses it. A repo that deploys to a live account wouldn’t get one: a person would review and merge every change. The CISO hasn’t signed.

## Downside

A bad change can go in with nobody looking. It ends early if any of the three starts deploying.

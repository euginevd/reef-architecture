# GEX-01

- **Number:** GEX-01
- **Owner:** Enterprise architect
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 23 December 2027, if it’s signed
- **Project:** aml-agents, travel-claims and this repo
- **Company:** Reef Bank, UnderCover and the group

*A draft allows nothing by itself. Agents merge here because of [DEC-37](../../decisions/dec-37-agents-merge.md). It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[STD-022.1](../../standards/std-022-change-control.md): every change “is reviewed by a person”. [STD-022.3](../../standards/std-022-change-control.md): coding agents “open pull requests and never merge them”.

## Why

One person looks after these repos, so nobody else is there to merge. Eugine chose to let agents merge in all three on 24 December 2026.

## Risk

A wrong or harmful change goes in with nobody looking. **Medium** while nothing is live. It would be **High** in a repo that deploys.

## In the meantime

- Every pull request has to pass its checks first.
- The enterprise architect reads through what agents merged, at each monthly [health check](../../docs/assurance.md#6-health-check). None has been run yet, and the first is due by 31 January 2027.
- Git keeps every version, so a change can be undone.
- Nothing these repos describe is running, and their deploy workflows are switched off.
- An agent’s merge signs nothing.

## End date

23 December 2027. That’s the latest it can last. Before then, AML-08 and TC-08 turn on a rule that a person has to approve each merge. Here, the owner turns on the same rule when a second person joins, or takes it back to the CISO.

## Who agreed

Eugine, for this demo, on 24 December 2026 ([DEC-37](../../decisions/dec-37-agents-merge.md)). In real production the chief information security officer approves it, and hasn’t. Then the business owner accepts what’s left.

## What’s left

Medium: a bad change sits in the repo until someone notices.

## Comes back early if

Any of these repos starts deploying to a live account, or a bad change gets through.

---
id: PAT-012
name: Secure delivery pipeline
owner: Chief information security officer
type: pattern
strength: must
---

One path from an idea to production, and no way around it.

1. The change starts from an issue, on a branch.
2. Checks run on the pull request: tests, leaked secrets, holes in the code and its packages, and the group’s rules as code.
3. A person who didn’t write it reviews it. Prod needs a second one.
4. The pipeline builds it once, from packages in the group’s registry, then signs it and lists what’s inside.
5. It signs in to the cloud with a token that lasts minutes, and only from the main branch.
6. The same signed build goes to dev, test and prod. Anything unsigned is refused.
7. It goes out to a few first, is watched, and can be undone in one step.

Meets: [PRI-006](../principles/pri-006-as-code.md), [STD-014.1](../standards/std-014-read-only.md), [STD-015](../standards/std-015-credentials.md), [STD-022](../standards/std-022-change-control.md) and [STD-024](../standards/std-024-supply-chain.md).

Why: an attacker who can change the pipeline can change everything.  
Passes: the image running in prod matches the signature from its own pull request.  
Fails: a developer builds on a laptop and uploads it.

# Contributing

People and coding agents follow the same rules, and they’re in [AGENTS.md](AGENTS.md). This is the short version.

1. **Start with an issue** for anything bigger than a typo. There’s a form for a mistake and one for a change.
2. **Branch from `main`,** and keep each pull request to one piece of work.
3. **Run the checks.** They need Python 3.9 or later, with nothing to install:
   ```sh
   python3 scripts/check.py        # every check, on the whole repo
   python3 scripts/test_check.py   # the checks themselves
   ```
4. **Open a pull request** and fill in its form. The same checks run on it.

## Rules worth knowing

- **Never invent a fact.** If something isn’t known, leave it blank and say so in the pull request.
- **Made-up only.** No keys, no real customer data and no real people’s details.
- **Write it once.** Each fact has one home, and other pages link to it.
- **IDs are never reused,** and a numbered heading on a docs/ page never changes, because other repos link to it.
- **An accepted decision isn’t edited.** A new one replaces it.
- **Anything not agreed yet** goes on [the proposed page](docs/proposed.md), and nowhere else.

To report a security problem, see the [security policy](SECURITY.md). Everyone here follows the [code of conduct](CODE_OF_CONDUCT.md).

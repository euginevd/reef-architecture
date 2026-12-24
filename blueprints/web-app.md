# Web app

![A web app has no public address of its own](../docs/images/web.svg)

- **Use it for:** an app that people open in a browser or on a phone, kept private behind the central edge.
- **Used by:** [Open banking](../designs/sharing.md) and [lending](../designs/lending.md), which are only designed.
- **Patterns:** [PAT-003](../patterns/pat-003-sign-in.md) when customers sign in, and [PAT-004](../patterns/pat-004-zero-trust.md) when staff do.
- **Standards:** [STD-013](../standards/std-013-sign-on.md), [STD-018](../standards/std-018-trusted-access.md), [STD-019](../standards/std-019-private.md) and [STD-049](../standards/std-049-vulnerability-management.md), on top of [Base](base.md). [STD-053](../standards/std-053-accessible.md) too when customers use it.
- **Code:** [blueprints/web-app](https://github.com/euginevd/landing-zones/tree/main/blueprints/web-app) in the landing-zones repo.

A person’s request goes through Cloudflare and the central edge, and never straight to the app.

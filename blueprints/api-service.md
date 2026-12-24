# API service

![Every call comes through one gateway, and every change goes out as an event](../docs/images/api-service.svg)

- **Use it for:** a service that answers other systems, and tells them when something has happened.
- **Used by:** the [account check](../designs/account-check.md), [open banking](../designs/sharing.md), the [underwriter’s interface](../designs/underwriter.md) and [new core banking](../designs/core-banking.md). They’re only designed.
- **Patterns:** [PAT-002](../patterns/pat-002-integration.md), [PAT-005](../patterns/pat-005-api-gateway.md) and [PAT-011](../patterns/pat-011-safe-failure.md).
- **Standards:** [STD-010](../standards/std-010-interfaces.md), [STD-015](../standards/std-015-credentials.md), [STD-019](../standards/std-019-private.md), [STD-038](../standards/std-038-immutable-logging.md) and [STD-051](../standards/std-051-apis.md), on top of [Base](base.md).

The gateway and the event stream are in [Integration](../platforms/integration.md).

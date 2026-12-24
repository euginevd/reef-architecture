# Integration

How systems ask each other for something, and hear that something has happened. **Owner:** head of cloud. **Run by:** the platform team.

*Not built yet. It’s only designed ([DEC-26](../decisions/dec-26-api-gateway.md)), and landing-zones has no code for it.*

| Tool | What it does | Where it reaches |
| --- | --- | --- |
| Amazon API Gateway | Checks who’s calling, limits how often, and logs it. Each company has its own area | Every API another system calls |
| Amazon EventBridge | Carries events from the system that owns the data to the ones that need it. Each company has its own stream | Systems inside one company |

- **A project gets:** a place to publish its API, a page in the catalogue, sign-in checks, limits and logs, and a stream to put events on.
- **Which to use:** [PAT-002](../patterns/pat-002-integration.md) says, and [PAT-005](../patterns/pat-005-api-gateway.md) says how the gateway works.
- **Between companies:** the gateway doesn’t make sharing all right. That needs [PAT-001](../patterns/pat-001-interface.md).
- **If it’s down:** each company’s area can fail or be cut off alone. The gateway takes the highest recovery tier of anything behind it.
- **Rules:** [STD-010](../standards/std-010-interfaces.md), [STD-015](../standards/std-015-credentials.md) and [STD-051](../standards/std-051-apis.md).
- **Not designed yet:** how systems in the data centres join the stream, what the catalogue runs on, and the settings in landing-zones.

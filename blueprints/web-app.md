# Web app

![A web app has no public address of its own](../docs/images/web.svg)

- **Use it for:** an app that people open in a browser or on a phone, kept private behind the central edge.
- **Used by:** [Open banking](../designs/sharing.md), [lending](../designs/lending.md) and [customer channels](../designs/channels.md), which are only designed.
- **Patterns:** [PAT-003](../patterns/pat-003-sign-in.md) when customers sign in, and [PAT-004](../patterns/pat-004-zero-trust.md) when staff do.
- **Standards:** [STD-018](../standards/std-018-trusted-access.md), on top of [Base](base.md). [STD-053](../standards/std-053-accessible.md) too when customers use it.
- **AI part:** optional, and off unless the app asks for it.
- **Code:** [blueprints/web-app](https://github.com/euginevd/landing-zones/tree/main/blueprints/web-app) in the landing-zones repo. It doesn’t have the AI part yet.

A person’s request goes through Cloudflare and the central edge, and never straight to the app.

## The AI part

For a web app where AI does some of the work, such as a chatbot or agents that read a document. The app stays a web app, and this is one more part of it.

- **Models:** Claude through Amazon Bedrock, processed in Sydney and Melbourne, from the [approved list](../docs/technology.md#2-ai-models).
- **Path:** the app calls Bedrock privately, never over the internet. People never reach the model directly.
- **Access:** each agent has its own identity, and can use only the models and tools it needs.
- **Records and limits:** every call is logged, spending has a limit, and one switch turns the AI off while the rest of the app keeps working.
- **Standards:** all seven [AI standards](../docs/standards.md#ai) and [STD-002](../standards/std-002-ai-class.md) apply too.

For an assistant that only answers from the group’s documents, use [AI assistant](ai-assistant.md). For agents with no web app, use [AI agent](ai-agent.md).

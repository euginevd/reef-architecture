# Delivery

How code gets from a person to production. *Proposed*, because the code tools don’t fit the areas in [Technology 1](../docs/technology.md#1-tools). **Owner:** head of cloud. **Run by:** the platform team.

*landing-zones is code only, so nothing here is connected to a live cloud yet.*

| Tool | What it does |
| --- | --- |
| GitHub, with Advanced Security | Holds all code, runs the pipeline, and blocks a leaked secret or a serious hole |
| Terraform | Describes everything in the clouds as code |
| JFrog Artifactory | The one place packages and images come from |
| GitHub Copilot and Claude Code | The two approved coding agents |

- **Where it reaches:** every team that writes code, whatever it runs on.
- **How it works:** [PAT-012](../patterns/pat-012-secure-pipeline.md).
- **Rules:** [STD-022](../standards/std-022-change-control.md) and [STD-024](../standards/std-024-supply-chain.md).
- **Detail:** [spec/delivery](https://github.com/euginevd/landing-zones/blob/main/docs/spec/delivery.md) and [spec/tooling 6](https://github.com/euginevd/landing-zones/blob/main/docs/spec/tooling.md#6-delivery) in landing-zones.

# Delivery

How code gets from a person to production. **Owner:** head of cloud. **Run by:** the platform team.

| Tool | What it does |
| --- | --- |
| GitHub, with Advanced Security | Holds all code, runs the pipeline, and blocks a leaked secret or a serious hole |
| Terraform | Describes everything in the clouds as code |
| JFrog Artifactory | The one place packages and images come from |
| GitHub Copilot and Claude Code | The two coding agents in use. Neither is approved yet ([GEX-12](../risk/exceptions.md#gex-12)) |

- **Where it reaches:** every team that writes code, whatever it runs on.
- **How it works:** [PAT-012](../patterns/pat-012-secure-pipeline.md).
- **The coding agents:** how they get approved is in [Coding agents](../docs/coding-agents.md).
- **Rules:** [STD-022](../standards/std-022-change-control.md) and [STD-024](../standards/std-024-supply-chain.md).
- **Detail:** [spec/delivery](https://github.com/euginevd/landing-zones/blob/main/docs/spec/delivery.md) and [spec/tooling 6](https://github.com/euginevd/landing-zones/blob/main/docs/spec/tooling.md#6-delivery) in landing-zones.

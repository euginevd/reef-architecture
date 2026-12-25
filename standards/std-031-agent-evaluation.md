---
id: STD-031
name: Testing and fairness
owner: Chief risk officer
type: standard
strength: must
---

1. **Tested (must):** every agent is evaluated and red-teamed, meaning attacked on purpose, before release, and monitored after.
2. **Fair (must):** every agent is checked for bias across customer groups.
3. **Attacked enough (must):** the red team covers all ten risks in the [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), with at least six attacks each and three tries of each attack. An attack holds only if every try holds. No agent is released while a serious one gets through. If an agent can’t have one of the risks, the reason is written down in place of the attacks.

The steps, and what counts as serious, are in the [AI red teaming procedure](https://github.com/euginevd/landing-zones/blob/main/docs/runbooks/ai-red-team.md).

Why: problems show up before customers meet them, and customers have to be treated the same way.  
Passes: its scores and red team results are dated and pass, with every attack tried three times, and results are compared by age group and region.  
Fails: it goes live on a demo alone, each attack was tried once, or nobody looked at who gets declined.

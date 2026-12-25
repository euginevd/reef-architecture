# Closed decisions

These are no longer in force. Each keeps its words, and its number is never used again. [Decisions](README.md) has the ones that are.

<a id="dec-02"></a>

## DEC-02: One fictional group

- **Number:** DEC-02
- **Owner:** Enterprise architect
- **Status:** Ended
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026. It describes the made-up group and not a choice about its architecture. [Context 1](../docs/context.md#1-group) has it

**Decision**

One fictional group, Reef Financial Group, across every project. A listed holding company owns the bank, the travel business and the health fund side by side.

**Rationale**

It’s a shape APRA knows.

<a id="dec-03"></a>

## DEC-03: Three companies

- **Number:** DEC-03
- **Owner:** Enterprise architect
- **Status:** Ended
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026. It describes the made-up group too. [Context 1](../docs/context.md#1-group) has the companies

**Decision**

The companies’ names, sizes and roles stand as written in [Context 1](../docs/context.md#1-group). UnderCover sells policies that an outside insurer underwrites. Health Assist is a full company and tenant, code hcla, on the same footing as the other two.

**Rationale**

Every doc tells the same story.

<a id="dec-07"></a>

## DEC-07: Group facts live here

- **Number:** DEC-07
- **Owner:** Enterprise architect
- **Status:** Replaced
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026, when it was joined into [DEC-25](dec-25-master-copy.md)

**Decision**

This repo holds what’s true for the group, security included. Each platform and solution has its own doc for the rest.

**Rationale**

Each fact has one home.

<a id="dec-08"></a>

## DEC-08: No glossary

- **Number:** DEC-08
- **Owner:** Enterprise architect
- **Status:** Ended
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026. It’s a rule about writing. [AGENTS.md](../AGENTS.md) has it

**Decision**

Context is the business only, and there’s no glossary. A term is spelled out where it first appears.

**Rationale**

Nobody has to look a word up somewhere else.

<a id="dec-09"></a>

## DEC-09: Repo name and folders

- **Number:** DEC-09
- **Owner:** Enterprise architect
- **Status:** Replaced
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026, when it was joined into [DEC-25](dec-25-master-copy.md)

**Decision**

The repo is called reef-architecture, with its rules split into principles, standards and patterns ([Context 6](../AGENTS.md)).

**Rationale**

People and arch-desk find a rule in the same place.

<a id="dec-10"></a>

## DEC-10: Start from the team template

- **Number:** DEC-10
- **Owner:** Enterprise architect
- **Status:** Replaced
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026, when it was joined into [DEC-04](dec-04-landing-zone.md)

**Decision**

A project that lands on the platform starts from its team template.

**Rationale**

It gets the shared controls from day one.

<a id="dec-12"></a>

## DEC-12: IRAP doesn’t apply

- **Number:** DEC-12
- **Owner:** Enterprise architect
- **Status:** Replaced
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026, when it was joined into [DEC-24](dec-24-iso-27001.md)

**Decision**

The Infosec Registered Assessors Program (IRAP) doesn’t apply. The government control mapping stays, for educational purposes.

**Rationale**

No company holds government data ([Assurance 11](../docs/assurance.md#11-irap)).

<a id="dec-13"></a>

## DEC-13: Very low appetite for sharing customer data

- **Number:** DEC-13
- **Owner:** Enterprise architect
- **Status:** Replaced
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026, when it was joined into [DEC-23](dec-23-risk-levels.md)

**Decision**

The risk appetite is very low for customer data reaching another company ([Context 2](../docs/context.md#2-drivers)).

**Rationale**

Trust and a clean record are two of the group’s goals.

<a id="dec-14"></a>

## DEC-14: Methods named only as sources

- **Number:** DEC-14
- **Owner:** Enterprise architect
- **Status:** Ended
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026. It’s a rule about writing. [Context 5.2](../docs/context.md#52-sources) has the sources

**Decision**

The two methods behind these docs are named only as sources, in [Context 5.2](../docs/context.md#52-sources).

**Rationale**

Both names are trademarks.

<a id="dec-15"></a>

## DEC-15: Common architecture names

- **Number:** DEC-15
- **Owner:** Enterprise architect
- **Status:** Ended
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026. It’s a rule about writing. [AGENTS.md](../AGENTS.md) has it

**Decision**

The docs use the names most enterprise architects use, each with a plain meaning where it first appears.

**Rationale**

An architect, an auditor or a coding agent from outside can follow them.

<a id="dec-17"></a>

## DEC-17: Seven attributes

- **Number:** DEC-17
- **Owner:** Enterprise security architect
- **Status:** Replaced
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026, when it was joined into [DEC-16](dec-16-business-led.md)

**Decision**

Seven attributes, not a long list.

**Rationale**

Few enough to trace and prove.

<a id="dec-22"></a>

## DEC-22: Old cryptography gone by 2030

- **Number:** DEC-22
- **Owner:** Enterprise security architect
- **Status:** Replaced
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** 24 December 2026, when it was joined into [DEC-20](dec-20-own-keys.md)

**Decision**

Old cryptography gone by the end of 2030.

**Rationale**

It’s the date the Australian Signals Directorate advises.

<a id="dec-32"></a>

## DEC-32: AWS is the main cloud

- **Number:** DEC-32
- **Owner:** Enterprise architect
- **Status:** Replaced
- **Signed by:** Eugine, by asking for it on 24 December 2026. A coding agent merged the pull request that adds this record
- **Good until:** Replaced by [DEC-33](dec-33-aws-reasons.md) on 24 December 2026, which corrects its reasons

**Decision**

Amazon Web Services (AWS) is the main cloud. New work goes there unless it needs something only Azure or Google Cloud has.

**Rationale**

Most of the group’s work already runs there, and one main cloud means fewer skills to hire and fewer designs to keep safe.

**Alternatives**

- **Spreading work evenly:** every control built and tested three times over.
- **One cloud only:** the group already relies on Microsoft for sign-in and security monitoring.

**Implications**

More depends on one supplier, so its exit plan matters most ([SUP-01](../risk/service-providers.md#sup-01)).

# AGENTS.md

For coding agents working in this repo, and the people who work with them. It’s the enterprise architecture and governance, risk and compliance (GRC) repository of Reef Financial Group, a made-up Australian financial group, and the master copy that other repos link back to. It’s text files and diagrams, plus one small script that checks them. Nothing runs, and nothing gets deployed.

## Rules for agents

1. **Merge your own pull request once every check passes,** and never before. That’s Eugine’s choice of 24 December 2026, for this repo. [STD-022.3](standards/std-022-change-control.md) says the opposite and stays the group’s rule, so this is listed as [GEX-01](risk/exceptions.md#gex-01), which Eugine agreed to until 23 December 2027 ([DEC-37](decisions/dec-37-agents-merge.md)). An agent’s merge signs nothing.
2. **Never invent a fact.** If something isn’t known, leave it blank and list it in the pull request. A blank in systems/, risk/ or compliance/ is fine. A guess isn’t. The one exception is yearly-cost and end-of-life in systems/: most are made up, and [Costs](docs/costs.md) says which.
3. **Keep one list of what’s proposed.** Anything Eugine hasn’t agreed to goes on [docs/proposed.md](docs/proposed.md), and nowhere else. Take it off only when Eugine agrees.
4. **Write it once.** Each fact has one home. Link to it from anywhere else.
5. **Never reuse an ID,** even after its file is gone.
6. **Made-up only.** No keys, no real customer data and no real people’s details. Don’t invent people either, apart from the people in [Roles 2](docs/roles.md#2-everyone), or a record of an approval, a review or a test that didn’t happen.
7. **Run the checks** before you open a pull request.
8. **Stop and ask** before anything that costs money, needs a key or makes something public.

## What each of the five is for

Together they’re the architecture library. Each fact sits in one of them, and the others link to it.

| Name | What it is | Where |
| --- | --- | --- |
| Principle | What the group believes | [principles/](principles) |
| Standard | A rule a design has to meet | [standards/](standards) |
| Pattern | The approved way to solve one problem | [patterns/](patterns) |
| Blueprint | A whole design to copy, made of patterns. Another name for a reference architecture | [blueprints/](blueprints/README.md) |
| Decision | What the group chose, and why | [decisions/](decisions/README.md) |

## Folder map

| Folder or file | What’s in it | Read by arch-desk |
| --- | --- | --- |
| [README.md](README.md) | What this is, and how to use it | No |
| [SECURITY.md](SECURITY.md) | How to report a problem. Without it, GitHub shows docs/security.md in its place, with broken links | No |
| [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | How to change something, in short, and how to behave | No |
| [policies/](policies/README.md) | What the group commits to, one file per policy | No |
| [risk/](risk/README.md) | How risk is handled, the registers, incidents, the board report and draft exceptions | No |
| [compliance/](compliance/README.md) | The laws, what covers each one, proof, the 2027 plan, and the checks live systems still need | No |
| [templates/](templates/README.md) | Blank forms for projects to fill in | No |
| [principles/](principles) | One file per principle | Yes, as rules |
| [standards/](standards) | One file each, security included. [docs/standards.md](docs/standards.md) lists them by group | Yes, as rules |
| [patterns/](patterns) | One file per approved way to do it | Yes, as rules |
| [blueprints/](blueprints/README.md) | Whole designs to copy, one page each | No |
| [designs/](designs/README.md) | The group’s own designs, one page each | No |
| [platforms/](platforms/README.md) | How each shared service works across the group, one page for each area | No |
| [systems/](systems/README.md) | One file per system Reef runs | Yes, for portfolio plans |
| [decisions/](decisions/README.md) | Group-wide decisions, numbered | No |
| [docs/](docs/README.md) | The architecture, background and roles | No |
| [docs/images/](docs/images) | The diagrams, one SVG file each | No |
| [scripts/](scripts) | The checks, and the samples that test them | No |
| [.github/](.github) | Runs the checks on every pull request, and holds the forms for issues and pull requests | No |

arch-desk reads every file in principles/, standards/ and patterns/, so keep anything that isn’t a rule out of those three. That includes a README.

- **Names with numbers:** “[Vision 1](docs/vision.md#1-principles)” means section 1 of docs/vision.md, and so on. Always make it a link. “[Risk 4](risk/risks.md#4-risks)” and “[Compliance 2](compliance/obligations.md#2-obligations)” are sections in those folders, so a file there can start at 4.
- **Headings with numbers:** one on a docs/ page never changes, because the handbook and other repos link to it. A new one also goes in [scripts/headings.txt](scripts/headings.txt).
- **Requirements** aren’t rules by themselves. Each one is checked through the rules listed in [Requirements 1](docs/requirements.md#1-coverage).
- **Tools:** the choices already have records in the landing-zones repo, so link to those and don’t copy them.
- **How things connect:** [Context 5.4](docs/context.md#54-metamodel) says what links to what. Keep those links whole.

## Rule files

Every file in principles/, standards/ and patterns/ is a rule. This is a whole one:

```
---
id: STD-001
name: Customer data stays in Australia
owner: Chief information security officer
type: standard
strength: must
---

Confidential and Restricted data, with its backups, logs and traces, is stored
and processed in Sydney and Melbourne only.

Why: Australian law and regulators keep their hold on it.
Passes: the database, its backups and the AI model all run in Sydney.
Fails: customer notes go to an AI model in another country.
```

- **ID:** PRI for a principle, STD for a standard and PAT for a pattern, then three digits. It never changes, and is never used twice.
- **File name:** the ID, then one or two words, in lower case with dashes, such as `std-001-residency.md`. The title can be longer.
- **Owner:** Chief information security officer, Chief risk officer or Architecture review board.
- **Type:** principle, standard or pattern, to match the folder.
- **Strength:** must or should.
- **Why, Passes and Fails:** one line each. End each line but the last with two spaces, so GitHub keeps them on separate lines.
- **A principle:** the rule is what it says, then “It passes when”. After its why comes “For a project”, which says what it means for one.
- **A pattern:** the rule is followed by its steps.
- **Parts:** a rule that covers several things numbers them, and other pages cite a part as `STD-003.2`. A part’s number doesn’t change either.
- **Length:** the whole text stays under 4,000 characters, and each “Why”, “For a project”, “Passes” and “Fails” line under 300. arch-desk cuts off anything longer, and nothing goes after the last line.
- **More detail:** where a rule names a section, link to the file that holds it.

## Policy files

Every policy is one page, with the same parts:

```
---
id: POL-003
name: Access control
owner: Chief information security officer
approver: Chief information officer
version: 0.1
status: draft
approved-on:
review-by: 2027-12-24
---

Purpose: one or two sentences.
Covers: who and what.
We commit to: numbered clauses.
Answers to: the rules in compliance/ that it meets.
Risks: the risks in risk/ it handles.
Standards: the standards under it.
```

- **File name:** the ID, then one or two words, in lower case with dashes, such as `pol-003-access-control.md`. The title can be longer.
- **Status:** draft, in use or approved. An approved one needs an approval date, and only a real approval gives it one.
- **Clauses:** numbered from 1, each a commitment and never a how. Other pages cite one as `POL-003.5`.
- **A new standard** goes on the “Standards” line of one policy, and in its group in [docs/standards.md](docs/standards.md).

## Registers and forms

- **Registers:** the tables in risk/ and compliance/. Each row starts with its ID, which is never used twice. Leave a cell empty if nobody has settled it, and the checks list it.
- **Obligations:** each one names what covers it, or its gap.
- **Exceptions:** a draft has its own page in risk/exceptions/, on the [risk and exception form](templates/exception-request.md). Nobody has signed one.
- **Forms:** one page each in templates/, starting with the five lines every record has, then the project and its company. Each names the policy, standard or page that asks for it. A filled copy stays in the project’s own repo.

## System files

One for each system, named after it:

```
---
name: aml-agents
code: amla
company: Reef Bank
owner: Head of financial crime
lifecycle: being built
runs-on: Landing zone, AWS
data-class: Restricted, tipping-off
recovery-tier: Important
yearly-cost: 194400
end-of-life: 2027-09-22
plan: keep
---

Agents that triage money laundering alerts, with an analyst deciding each one.
```

- **Lifecycle:** blueprint, being built, in use, being retired or retired. A retired system stays, so its code is never used again.
- **Yearly cost:** whole Australian dollars, with no sign or commas. [Costs](docs/costs.md) adds them up.
- **End of life:** the exact day its support, contract or AI model could end. [Costs 3](docs/costs.md#3-end-of-life-dates) says which, and where a published one comes from.
- **Plan:** keep, replace or retire.
- **The list:** [systems/README.md](systems/README.md) repeats the owner, tier, date and plan. Change both, and the checks compare them.
- **Blanks:** keep the line and leave it empty. The checks list each one, and arch-desk shows it as a gap.

## Records

Each decision is one file, named by its number and a few plain words, such as `dec-04-landing-zone.md`. It starts with the same five lines:

```
# DEC-04: One landing zone

- **Number:** DEC-04
- **Owner:** Enterprise architect
- **Status:** Accepted
- **Signed by:** Eugine, by merging the pull request that adds this record
- **Good until:** A new decision replaces it
```

Then it says what was chosen, and why. The status is draft, accepted, replaced or ended. An accepted record’s choice is never edited: a new decision replaces it. An agent can write a draft, and can’t sign one, even when it merges the pull request. It writes “Accepted” only for a choice Eugine made, and says so on the “Signed by” line. One that’s been joined into another is marked “Replaced” and says where it went, and its number is never used again. Closed records move to [decisions/closed.md](decisions/closed.md), word for word. [Decisions](decisions/README.md#the-five-lines) has the rest.

## Blueprints, designs and docs

- **Blueprints:** one page each in blueprints/, with its diagram, what it’s for, the patterns and standards it uses, who uses it, and a link to its code in landing-zones or a line saying there isn’t any yet.
- **Designs:** one page each in designs/, with what it’s for, the design, the blueprint, patterns and standards it uses, its trade-offs (threats, a simpler option, what can be swapped, tier and cost), who owns it, the rules it meets, the results a test should give and what isn’t known yet. It says that no test has been run.
- **Platforms:** one page for each area in platforms/, short enough for one screen: what it is, its tools, what a project gets, who runs it, the rules, where the detail is and what isn’t designed yet. The build detail stays in landing-zones.
- **Names:** use a role, such as the enterprise architect. Eugine’s name stays here, in the records and on docs/proposed.md, where it matters who decided.
- **Docs:** plain Australian English and short sentences. Spell out a term where it first appears. There’s no glossary.

## Diagrams

One SVG file each in docs/images/, shown on at least one page with alt text that says the point it makes. One look for all of them:

- **Shapes:** a rounded box is a part, a tinted frame is a group, and an arrow shows which way something goes. A blue box is the part the picture is about.
- **Colours:** grey lines, dark text and one blue, on the file’s own light background, so it reads the same in GitHub’s dark mode. A loop of steps names who does each one in its box, and only the step the title is about is blue.
- **Words:** a bold name with a short line under it. Text stays as text, at 13 for names and never under 11.5 on a drawing 760 wide.
- **Facts:** nothing in a picture that isn’t in this repo or landing-zones. No made-up addresses, sizes or products.

## Checks

Python 3.9 or later, with nothing to install:

```sh
python3 scripts/check.py        # every check, on the whole repo
python3 scripts/test_check.py   # the checks themselves, on good and broken samples
```

`python3 scripts/check.py --only parts ids` runs some of them. Both scripts run on every pull request.

| Check | What it looks for |
| --- | --- |
| parts | Every rule file has its five top lines, the rule, one “Why”, one “Passes” and one “Fails” |
| kind | The type matches the folder, and the strength is must or should |
| owner | It’s one of the three roles that own rules |
| ids | Each one is unique, starts its file name with one or two words after it, and was never used by a file that’s gone |
| requirements | All 11 have at least one rule, each rule named there exists, and every need in Security 3.1 leads to one |
| systems | Every line in the format is there, a cost, date or plan is written the right way, and systems/README.md matches the files. A blank is allowed, and gets listed |
| costs | The totals in docs/costs.md match the pages in systems/ |
| decisions | Each record starts with the five lines, closed ones too, and none uses a closed number |
| policies | Each one has every line in the format, its ID starts its file name, and an approved one has an approval date |
| coverage | Every standard is on the “Standards” line of exactly one policy |
| registers | Every ID in risk/ and compliance/ is unique. A blank is allowed, and gets listed |
| exceptions | Each draft ends when the register says it does, and its owner isn’t the one who approves it |
| obligations | Each one names what covers it, or its gap |
| evidence | Every Evidence column in docs/, risk/ and compliance/ starts with one of the four levels, or None |
| testing | Each standard is on the testing page, with its test or as one that has none |
| designs | Each design names an obligation, and the blueprint it uses lists it |
| templates | Each form names a policy, standard or page that asks for it, and that exists |
| headings | No numbered heading on a docs/ page has gone or changed, going by scripts/headings.txt |
| links | Every link to another file works, and so does the section it points to |
| images | Every image a page shows is in the repo and has alt text, and every file in docs/images/ is shown on a page |
| made-up | No keys, email addresses, phone numbers or payment card numbers |

A new check needs a broken sample in scripts/samples/broken/ that it must catch. The made-up check can’t tell a real name from a made-up one, so a person still has to look.

# AGENTS.md

For coding agents working in this repo, and the people who work with them. It’s the enterprise architecture and governance, risk and compliance (GRC) repository of Reef Financial Group, a made-up Australian financial group, and the master copy that other repos link back to. It’s text files and diagrams, plus one small script that checks them. Nothing runs, and nothing gets deployed.

## Rules for agents

1. **Merge your own pull request once every check passes,** and never before. That’s Eugine’s choice of 24 December 2026, for this repo. [STD-025](standards/std-025-coding-agents.md) says the opposite and stays the group’s rule, so this is listed as [GEX-01](risk/exceptions.md#gex-01). An agent’s merge signs nothing.
2. **Never invent a fact.** If something isn’t known, leave it blank and list it in the pull request. A blank in systems/, risk/ or compliance/ is fine. A guess isn’t. The one exception is yearly-cost and end-of-life in systems/: most are made up, and [Costs](docs/costs.md) says which.
3. **Keep the mark.** Anything marked *proposed* keeps that mark until Eugine agrees to it.
4. **Write it once.** Each fact has one home. Link to it from anywhere else.
5. **Never reuse an ID,** even after its file is gone.
6. **Made-up only.** No keys, no real customer data and no real people’s details. Don’t invent people either, or a record of an approval, a review or a test that didn’t happen.
7. **Run the checks** before you open a pull request.
8. **Stop and ask** before anything that costs money, needs a key or makes something public.

## Folder map

| Folder or file | What’s in it | Read by arch-desk |
| --- | --- | --- |
| [README.md](README.md) | What this is, and how to use it | No |
| [policies/](policies/README.md) | What the group commits to, one file per policy | No |
| [risk/](risk/strategy.md) | How risk is handled, and the registers | No |
| [compliance/](compliance/rules.md) | The laws, what covers each one, and proof | No |
| [templates/](templates/README.md) | Blank forms for projects to fill in | No |
| [principles/](principles) | One file per principle | Yes, as rules |
| [standards/](standards) | One file each, security included. [docs/standards.md](docs/standards.md) lists them by section | Yes, as rules |
| [patterns/](patterns) | One file per approved way to do it | Yes, as rules |
| [reference/](reference) | Reference designs to copy from | No |
| [designs/](designs) | The group’s own designs, one page each | No |
| [platforms/](platforms) | How each shared service works across the group, one page for each area | No |
| [systems/](systems) | One file per system Reef runs | Yes, for portfolio plans |
| [decisions/](decisions/README.md) | Group-wide decisions, numbered | No |
| [docs/](docs) | The architecture, background and roles | No |
| [docs/images/](docs/images) | The diagrams, one SVG file each | No |
| [scripts/](scripts) | The checks, and the samples that test them | No |
| [.github/workflows/](.github/workflows) | Runs the checks on every pull request | No |

arch-desk reads every file in principles/, standards/ and patterns/, so keep anything that isn’t a rule out of those three. That includes a README.

- **Names with numbers:** “[Vision 1](docs/vision.md#1-principles)” means section 1 of docs/vision.md, and so on. Always make it a link. “[Standards 6](docs/standards.md#standards-6)” is a row in docs/standards.md. “[Risk 4](risk/risks.md#4-risks)” and “[Compliance 2](compliance/obligations.md#2-obligations)” are sections in those folders, so a file there can start at 4. “[Templates 4](templates/privacy-impact.md)” is a form.
- **Headings with numbers:** one on a docs/ page never changes, because the handbook and other repos link to it. If its words move, the heading stays with a pointer to their new home. A new one also goes in [scripts/headings.txt](scripts/headings.txt).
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
- **More detail:** where a rule names a section, link to the file that holds it.

## Policy files

Every policy is one page, with the same parts. The format is *proposed*:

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
Standards: a link to its row in the README.
```

- **File name:** the ID, then one or two words, in lower case with dashes, such as `pol-003-access-control.md`. The title can be longer.
- **Status:** draft, in use or approved. An approved one needs an approval date, and only a real approval gives it one.
- **The rest:** [Policies 3](policies/README.md#3-format) has it. A new standard also goes under its policy in [Policies 13](policies/README.md#13-coverage).

## Registers and forms

- **Registers:** the tables in risk/ and compliance/. Each row starts with its ID, which is never used twice. Leave a cell empty if nobody has settled it, and the checks list it.
- **Obligations:** each one names what covers it, or its gap.
- **Forms:** one page each in templates/, starting with the five lines every record has, then the project and its company. Each names the policy, standard or page that asks for it. A filled copy stays in the project’s own repo.

## System files

One for each system, named after it. The format is *proposed*:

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
---

Agents that triage money laundering alerts, with an analyst deciding each one.
```

- **Lifecycle:** blueprint, being built, in use, being retired or retired. A retired system stays, so its code is never used again.
- **Yearly cost:** whole Australian dollars, with no sign or commas. [Costs](docs/costs.md) adds them up.
- **End of life:** the exact day its support, contract or AI model could end. [Costs 3](docs/costs.md#3-end-of-life-dates) says which, and where a published one comes from.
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

Then it says what was chosen, and why. The status is draft, accepted, replaced or ended. An accepted record is never edited: a new decision replaces it. An agent can write a draft, and can’t sign one, even when it merges the pull request. It writes “Accepted” only for a choice Eugine made, and says so on the “Signed by” line. [Decisions 4](decisions/README.md#the-five-lines) has the rest.

## Reference designs and docs

- **Reference designs:** one file each, with its diagram, what it’s for, who uses it and a link to its blueprint in the landing-zones repo, or a line saying there isn’t one yet.
- **Designs:** one page each in designs/, with what it’s for, the design, who owns it, the rules it meets, the results a test should give and what isn’t known yet. It says that no test has been run. reference/ stays for designs that teams copy.
- **Platforms:** one page for each area in platforms/, short enough for one screen: what it is, its tools, what a project gets, who runs it, the rules, where the detail is and what isn’t designed yet. The build detail stays in landing-zones.
- **Docs:** plain Australian English and short sentences. Spell out a term where it first appears. There’s no glossary.

## Diagrams

One SVG file each in docs/images/, shown on at least one page with alt text that says the point it makes. One look for all of them:

- **Shapes:** a rounded box is a part, a tinted frame is a group, and an arrow shows which way something goes. A blue box is the part the picture is about.
- **Colours:** grey lines, dark text and one blue, on the file’s own light background, so it reads the same in GitHub’s dark mode.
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
| systems | Every line in the format is there, and a cost or end-of-life date is written the right way. A blank is allowed, and gets listed |
| costs | The totals in docs/costs.md match the pages in systems/ |
| decisions | Each record starts with the five lines |
| policies | Each one has every line in the format, its ID starts its file name, and an approved one has an approval date |
| coverage | Every standard is listed once in policies/README.md, under a policy or under “No policy” |
| registers | Every ID in risk/ and compliance/ is unique. A blank is allowed, and gets listed |
| obligations | Each one names what covers it, or its gap |
| templates | Each form names a policy, standard or page that asks for it, and that exists |
| headings | No numbered heading on a docs/ page has gone or changed, going by scripts/headings.txt |
| links | Every link to another file works, and so does the section it points to |
| images | Every image a page shows is in the repo and has alt text, and every file in docs/images/ is shown on a page |
| made-up | No keys, email addresses, phone numbers or payment card numbers |

A new check needs a broken sample in scripts/samples/broken/ that it must catch. The made-up check can’t tell a real name from a made-up one, so a person still has to look.

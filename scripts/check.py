#!/usr/bin/env python3
"""Checks every file in this repo. Python only, with nothing to install.

    python3 scripts/check.py                     every check
    python3 scripts/check.py --only parts ids    some of them
    python3 scripts/check.py --root FOLDER       another copy of the repo

It prints each problem as "check: file: what's wrong", then lists the blanks in
systems/, policies/, risk/ and compliance/. Blanks are allowed. It exits with 1 if there's any problem.
"""

import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

RULE_FOLDERS = {"principles": ("principle", "PRI"), "standards": ("standard", "STD"), "patterns": ("pattern", "PAT")}
RULE_KEYS = ["id", "name", "owner", "type", "strength"]
OWNERS = {"Chief information security officer", "Chief risk officer", "Architecture review board"}
SYSTEM_KEYS = ["name", "code", "company", "owner", "lifecycle", "runs-on", "data-class", "recovery-tier", "yearly-cost", "end-of-life", "plan"]
PLANS = {"keep", "replace", "retire"}
YEARLY_COST = r"[1-9]\d*"  # Australian dollars
COSTS = "docs/costs.md"
SHARED = {"Group", "Every company"}  # added up together, as "Shared by the group"
RECORD_LINES = ["Number", "Owner", "Status", "Signed by", "Good until"]
RECORD_STATUSES = {"Draft", "Accepted", "Replaced", "Ended"}
REQUIREMENTS = [f"REQ-{n:02}" for n in range(1, 12)]
POLICY_KEYS = ["id", "name", "owner", "approver", "version", "status", "approved-on", "review-by"]
POLICY_STATUSES = {"draft", "in use", "approved"}
POLICY_PARTS = ["Purpose", "Covers", "We commit to", "Answers to", "Risks", "Standards"]
DATE = r"\d{4}-\d{2}-\d{2}"
LEVELS = ("Designed", "In code", "Tested with mocks", "Proven live", "None")
NOTHING = {"", "nothing", "nothing here", "none"}  # an obligation with this in "What covers it" needs a gap
MOVED_FORM = "risk-acceptance.md"  # a pointer to the form it joined
HEADINGS = "scripts/headings.txt"
SAMPLES = "scripts/samples"  # broken on purpose, so left out

SECRETS = {
    "a private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "an AWS access key": r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",
    "a GitHub token": r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})",
    "an AI provider key": r"\bsk-[A-Za-z0-9_-]{20,}",
    "a Google API key": r"\bAIza[0-9A-Za-z_-]{35}",
    "a password or key with a value": r"(?i)\b(?:password|passwd|secret|api[_-]?key|access[_-]?token)\s*[=:]\s*['\"]?[A-Za-z0-9/+_-]{12,}",
}
EMAIL = r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b"
PHONE = r"(?<![\w-])(?:\+61\s?|0)[2-478](?:[\s-]?\d){8}(?![\w-])"
CARD = r"(?<![\w-])\d(?:[ -]?\d){12,18}(?![\w-])"


def short_name(path, file_id):
    """Whether a file name is its ID, then one or two words, in lower case with dashes."""
    return re.fullmatch(re.escape(file_id.lower()) + r"(?:-[a-z0-9]+){1,2}\.md", path.name)


def front_matter(text):
    """The top lines as (key, value) pairs, and the text under them."""
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        return None, text
    pairs = []
    for line in match[1].splitlines():
        key, _, value = line.partition(":")
        pairs.append((key.strip(), value.split(" #")[0].strip()))
    return pairs, match[2]


def real_day(text):
    """Whether it's a day that exists, written like 2031-06-30."""
    try:
        return bool(re.fullmatch(DATE, text)) and bool(date.fromisoformat(text))
    except ValueError:
        return False


def without_code(text):
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", text)


def plain(text):
    """Markdown with its links and anchors taken off."""
    text = re.sub(r"<[^>]+>", "", text)
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)


def tables(text):
    """Every table in a page, as (its headings, its rows)."""
    for block in re.findall(r"(?:^\|.*\|[ \t]*(?:\n|\Z))+", without_code(text), re.M):
        rows = [[cell.strip() for cell in line.strip()[1:-1].split("|")] for line in block.splitlines()]
        if len(rows) > 2 and all(re.fullmatch(r":?-+:?", cell) for cell in rows[1]):
            yield [plain(cell) for cell in rows[0]], [[plain(cell).strip() for cell in row] for row in rows[2:]]


def section(text, name):
    """What's under a level 2 heading, with or without a number in front."""
    match = re.search(rf"^## (?:\d+\. )?{name}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return match[1] if match else ""


def anchors(text):
    """Every place in a page that a link can point to."""
    found = set(re.findall(r"""<a\s[^>]*\b(?:id|name)=["']([^"']+)""", text))
    counts = {}
    for heading in re.findall(r"^#{1,6} +(.+?)\s*$", re.sub(r"^```.*?^```", "", text, flags=re.S | re.M), re.M):
        name = re.sub(r"[^\w\- ]", "", plain(heading).lower().replace("`", "")).replace(" ", "-")
        found.add(f"{name}-{counts[name]}" if name in counts else name)
        counts[name] = counts.get(name, 0) + 1
    return found


def luhn(digits):
    total = 0
    for i, digit in enumerate(reversed(digits)):
        n = int(digit) * (2 if i % 2 else 1)
        total += n - 9 if n > 9 else n
    return total % 10 == 0


class Repo:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.problems = []
        self.blanks = []
        self.files = sorted(
            p for p in self.root.rglob("*")
            if p.is_file() and ".git" not in p.relative_to(self.root).parts
            and "__pycache__" not in p.parts and not self.name(p).startswith(SAMPLES + "/")
        )
        self.pages = [p for p in self.files if p.suffix == ".md"]
        self.rules = [p for p in self.files if self.name(p).split("/")[0] in RULE_FOLDERS]
        self.systems = [p for p in self.files if self.name(p).startswith("systems/") and p.name != "README.md"]
        self.decisions = [p for p in self.files if self.name(p).startswith("decisions/") and p.name not in ("README.md", "closed.md")]
        self.policies = [p for p in self.files if self.name(p).startswith("policies/") and p.name != "README.md"]
        self.templates = [p for p in self.files if self.name(p).startswith("templates/") and p.name not in ("README.md", MOVED_FORM)]
        self.registers = [p for p in self.pages if self.name(p).split("/")[0] in ("risk", "compliance")]

    def name(self, path):
        return path.relative_to(self.root).as_posix()

    def problem(self, check, where, what):
        self.problems.append((check, where if isinstance(where, str) else self.name(where), what))

    # Each check below is one line of the list in AGENTS.md.

    def parts(self):
        """Every rule file has its five top lines, the rule, one Why, one Passes and one Fails."""
        for folder in RULE_FOLDERS:
            if not any(self.name(p).startswith(folder + "/") for p in self.rules):
                self.problem("parts", folder + "/", "has no rules")
        for path in self.rules:
            if path.suffix != ".md":
                self.problem("parts", path, "isn't a rule file, and arch-desk reads everything in this folder")
                continue
            top, body = front_matter(path.read_text(encoding="utf-8"))
            if top is None:
                self.problem("parts", path, "has no top lines between --- and ---")
                continue
            if [key for key, _ in top] != RULE_KEYS:
                self.problem("parts", path, f"top lines must be {', '.join(RULE_KEYS)}, in that order")
            for key, value in top:
                if key in RULE_KEYS and not value:
                    self.problem("parts", path, f"{key} is blank")
            if not re.split(r"^(?:Why|Passes|Fails):", body, maxsplit=1, flags=re.M)[0].strip():
                self.problem("parts", path, "has no rule above its Why")
            for part in ("Why", "Passes", "Fails"):
                count = len(re.findall(rf"^{part}: *\S", body, re.M))
                if count != 1:
                    self.problem("parts", path, f"needs one {part} line, and has {count}")

    def kind(self):
        """The type matches the folder, and the strength is must or should."""
        for path, top in self.rule_tops():
            expected = RULE_FOLDERS[self.name(path).split("/")[0]][0]
            if top.get("type") != expected:
                self.problem("kind", path, f"type is {top.get('type')!r}, and this folder holds {expected!r}")
            if top.get("strength") not in ("must", "should"):
                self.problem("kind", path, f"strength is {top.get('strength')!r}, not must or should")

    def owner(self):
        """The owner is one of the three roles that own rules."""
        for path, top in self.rule_tops():
            if top.get("owner") not in OWNERS:
                self.problem("owner", path, f"owner {top.get('owner')!r} isn't one of: {', '.join(sorted(OWNERS))}")

    def ids(self):
        """Each ID is unique, starts its file name with one or two words after it, and was never used by a file that's gone."""
        seen = {}
        for path, top in self.rule_tops():
            rule_id = top.get("id", "")
            prefix = RULE_FOLDERS[self.name(path).split("/")[0]][1]
            if not re.fullmatch(prefix + r"-\d{3}", rule_id):
                self.problem("ids", path, f"ID {rule_id!r} should be {prefix} and three digits")
            if not short_name(path, rule_id):
                self.problem("ids", path, f"file name should be {rule_id.lower()}, then one or two words")
            seen.setdefault(rule_id, []).append((path, top.get("name")))
        for path in self.decisions:
            match = re.match(r"(dec-\d{2,})-", path.name)
            if not match or not short_name(path, match[1]):
                self.problem("ids", path, "file name should be its number, then one or two words, such as dec-04-landing-zone.md")
                continue
            number = re.search(r"^- \*\*Number:\*\* *(\S+)", path.read_text(encoding="utf-8"), re.M)
            if not number or number[1].lower() != match[1]:
                self.problem("ids", path, "its number doesn't match its file name")
            seen.setdefault(match[1].upper(), []).append((path, None))
        for path in self.policies:
            top = dict(front_matter(path.read_text(encoding="utf-8"))[0] or [])
            seen.setdefault(top.get("id", ""), []).append((path, top.get("name")))
        for rule_id, uses in seen.items():
            for path, _ in uses[1:]:
                self.problem("ids", path, f"{rule_id} is already used by {self.name(uses[0][0])}")
        for rule_id, old_path, old_name in self.retired():
            for path, name in seen.get(rule_id, []):
                if self.name(path) != old_path and (name is None or name != old_name):
                    self.problem("ids", path, f"{rule_id} was used by {old_path}, which is gone, so it can't be used again")

    def retired(self):
        """(ID, file, name) for each rule, decision or policy that Git shows was deleted."""
        def git(*args):
            return subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, text=True, encoding="utf-8")

        where = git("rev-parse", "--show-toplevel")
        if where.returncode or Path(where.stdout.strip()).resolve() != self.root:
            print("Note: this folder isn't a Git repo, so IDs of deleted files weren't checked.")
            return
        if git("rev-parse", "--is-shallow-repository").stdout.strip() == "true":
            self.problem("ids", ".", "Git history is cut short, so deleted IDs can't be checked. Run: git fetch --unshallow")
            return
        log = git("log", "--diff-filter=D", "--no-renames", "--name-only", "--format=commit %H", "--", *RULE_FOLDERS, "decisions", "policies")
        commit = None
        for line in log.stdout.splitlines():
            if line.startswith("commit "):
                commit = line[7:]
            match = re.match(r"(?:principles|standards|patterns|decisions|policies)/((?:pri|std|pat|dec|pol)-\d+)-", line)
            if match:
                left = git("ls-tree", "--name-only", commit, line.split("/")[0] + "/").stdout
                if f"/{match[1]}-" in left:  # renamed, and it kept its ID
                    continue
                top, _ = front_matter(git("show", f"{commit}^:{line}").stdout)
                yield match[1].upper(), line, dict(top or []).get("name")

    def requirements(self):
        """All 11 requirements have at least one rule, each rule named there exists, and every need leads to one."""
        page = self.root / "docs/requirements.md"
        if not page.exists():
            self.problem("requirements", "docs/requirements.md", "is missing")
            return
        text = plain(page.read_text(encoding="utf-8"))
        coverage = re.search(r"^## [^\n]*Coverage\n(.*?)(?=^## |\Z)", text, re.S | re.M)
        rows = dict(re.findall(r"^\| *(REQ-\d+) *\|(.*)\|\s*$", coverage[1] if coverage else "", re.M))
        exists = {top.get("id") for _, top in self.rule_tops()}
        for requirement in REQUIREMENTS:
            named = re.findall(r"\b(?:PRI|STD|PAT)-\d{3}\b", rows.get(requirement, ""))
            if not named:
                self.problem("requirements", page, f"{requirement} has no rule that checks it")
            for rule_id in named:
                if rule_id not in exists:
                    self.problem("requirements", page, f"{requirement} names {rule_id}, which doesn't exist")
        for requirement in sorted(set(rows) - set(REQUIREMENTS)):
            self.problem("requirements", page, f"{requirement} isn't one of the {len(REQUIREMENTS)}")
        needs = self.root / "docs/security.md"
        if not needs.exists():
            self.problem("requirements", "docs/security.md", "is missing, so the needs can't be checked")
            return
        text = plain(needs.read_text(encoding="utf-8"))
        table = re.search(r"^### [^\n]*Traceability\n(.*?)(?=^#{2,3} |\Z)", text, re.S | re.M)
        rows = re.findall(r"^\| *([^|\n]+?) *\|.*\|(.*)\| *$", table[1] if table else "", re.M)
        rows = [(need, cell) for need, cell in rows if need not in ("Attribute", "---")]
        if not rows:
            self.problem("requirements", needs, "has no needs in its Traceability table")
        for need, cell in rows:
            named = re.findall(r"\bREQ-\d{2}\b", cell)
            if not named:
                self.problem("requirements", needs, f"the need {need!r} has no requirement")
            for requirement in named:
                if requirement not in REQUIREMENTS:
                    self.problem("requirements", needs, f"the need {need!r} names {requirement}, which doesn't exist")

    def systems_check(self):
        """Every line in the format is there, and the list in systems/README.md matches. A blank is allowed, and gets listed."""
        if not self.systems:
            self.problem("systems", "systems/", "has no systems")
        for path in self.systems:
            top, body = front_matter(path.read_text(encoding="utf-8"))
            if [key for key, _ in top or []] != SYSTEM_KEYS:
                self.problem("systems", path, f"top lines must be {', '.join(SYSTEM_KEYS)}, in that order")
                continue
            lines = dict(top)
            if lines["yearly-cost"] and not re.fullmatch(YEARLY_COST, lines["yearly-cost"]):
                self.problem("systems", path, "yearly-cost must be whole dollars, like 24000000, or be blank")
            if lines["end-of-life"] and not real_day(lines["end-of-life"]):
                self.problem("systems", path, "end-of-life must be a day, like 2031-06-30, or be blank")
            if lines["plan"] and lines["plan"] not in PLANS:
                self.problem("systems", path, "plan must be keep, replace or retire, or be blank")
            blank = [key for key, value in top if not value]
            if not body.strip():
                blank.append("what it does")
            if blank:
                self.blanks.append((self.name(path), blank))
        self.systems_list()

    def systems_list(self):
        """The table in systems/README.md says what the files say."""
        page = self.root / "systems/README.md"
        if not page.is_file():
            self.problem("systems", "systems/README.md", "is missing")
            return
        keys = {"System": "name", "Owner": "owner", "Recovery tier": "recovery-tier", "End of life": "end-of-life", "Plan": "plan"}
        rows, company = {}, ""
        for headings, cells in tables(page.read_text(encoding="utf-8")):
            for row in cells:
                line = dict(zip(headings, row))
                company = line.get("Company") or company
                rows[line.get("System")] = {**line, "Company": company}
        for path in self.systems:
            top = dict(front_matter(path.read_text(encoding="utf-8"))[0] or [])
            row = rows.pop(top.get("name"), None)
            if row is None:
                self.problem("systems", page, f"{top.get('name')} isn't on the list")
                continue
            for heading, key in {"Company": "company", **keys}.items():
                if row.get(heading, "").lower() != top.get(key, "").lower():
                    self.problem("systems", page, f"{top.get('name')}: {heading} doesn't match its file")
        for name in rows:
            self.problem("systems", page, f"{name} is on the list, and has no file")

    def costs_check(self):
        """The totals in docs/costs.md match the pages in systems/."""
        want = {}
        for path in self.systems:
            top = dict(front_matter(path.read_text(encoding="utf-8"))[0] or [])
            cost = re.fullmatch(YEARLY_COST, top.get("yearly-cost", ""))
            if top.get("yearly-cost") and not cost:
                return  # the systems check says so
            if cost:
                company = "Shared by the group" if top.get("company") in SHARED else top.get("company")
                for name in (company, "Total"):
                    want[name] = want.get(name, 0) + int(cost[0])
        page = self.root / COSTS
        if not page.is_file():
            if want:
                self.problem("costs", COSTS, "is missing, so nothing adds up the costs in systems/")
            return
        rows = re.findall(r"^\|\s*\**([^|*]+?)\**\s*\|\s*\**A\$([\d,]+)\**\s*\|\s*$", page.read_text(encoding="utf-8"), re.M)
        have = {name: int(cost.replace(",", "")) for name, cost in rows}
        for name in sorted({*want, *have}):
            if want.get(name) != have.get(name):
                says, adds = (f"A${n:,}" if n is not None else "nothing" for n in (have.get(name), want.get(name)))
                self.problem("costs", COSTS, f"{name} is {says}, and the pages add up to {adds}")

    def decisions_check(self):
        """Each record starts with the five lines."""
        if not self.decisions:
            self.problem("decisions", "decisions/", "has no records")
        records = [(p, p.read_text(encoding="utf-8")) for p in self.decisions]
        closed = self.root / "decisions" / "closed.md"
        if closed.exists():
            parts = re.split(r"(?m)^## (?=DEC-)", closed.read_text(encoding="utf-8"))[1:]
            records += [(closed, "# " + part) for part in parts]
            open_ids = {p.name[:6] for p in self.decisions}
            for part in parts:
                if part[:6].lower() in open_ids:
                    self.problem("decisions", closed, f"{part[:6]} is closed, so no other record can use it")
        for path, text in records:
            lines = [l for l in text.splitlines() if l.strip() and not l.startswith("# ")]
            found = [re.match(r"- \*\*(.+?):\*\* *(.*)", line) for line in lines[:5]]
            if [m[1] if m else None for m in found] != RECORD_LINES:
                self.problem("decisions", path, f"must start with {', '.join(RECORD_LINES)}")
                continue
            for match in found:
                if not match[2].strip():
                    self.problem("decisions", path, f"{match[1]} is blank")
            if found[2][2] and found[2][2] not in RECORD_STATUSES:
                self.problem("decisions", path, f"status {found[2][2]!r} isn't draft, accepted, replaced or ended")

    def policies_check(self):
        """Each policy has every line in the format, its ID starts its file name, and an approved one has a date."""
        if not self.policies:
            self.problem("policies", "policies/", "has no policies")
        for path in self.policies:
            top, body = front_matter(path.read_text(encoding="utf-8"))
            if [key for key, _ in top or []] != POLICY_KEYS:
                self.problem("policies", path, f"top lines must be {', '.join(POLICY_KEYS)}, in that order")
                continue
            values = dict(top)
            if not re.fullmatch(r"POL-\d{3}", values["id"]) or not short_name(path, values["id"]):
                self.problem("policies", path, f"file name should be {values['id'].lower()}, then one or two words")
            for key, value in top:
                if not value and key != "approved-on":
                    self.problem("policies", path, f"{key} is blank")
            if values["status"] not in POLICY_STATUSES:
                self.problem("policies", path, f"status {values['status']!r} isn't draft, in use or approved")
            if values["status"] == "approved" and not values["approved-on"]:
                self.problem("policies", path, "is approved, and has no approval date")
            for key in ("approved-on", "review-by"):
                if values[key] and not re.fullmatch(DATE, values[key]):
                    self.problem("policies", path, f"{key} isn't a date such as 2027-12-24")
            if not values["approved-on"]:
                self.blanks.append((self.name(path), ["approved-on"]))
            found = re.findall(rf"^({'|'.join(POLICY_PARTS)}):", body, re.M)
            if found != POLICY_PARTS:
                self.problem("policies", path, f"must have {', '.join(POLICY_PARTS)}, once each and in that order")
                continue
            for part in POLICY_PARTS:
                if part != "We commit to" and not re.search(rf"^{part}: *\S", body, re.M):
                    self.problem("policies", path, f"{part} is blank")
            clauses = body.split("We commit to:")[1].split("Answers to:")[0]
            numbers = [int(n) for n in re.findall(r"^(\d+)\. +\S", clauses, re.M)]
            if not numbers or numbers != list(range(1, len(numbers) + 1)):
                self.problem("policies", path, "its clauses must be numbered from 1, with none missing")

    def coverage(self):
        """Every standard is listed once, on the Standards line of the policy it sits under."""
        standards = {top.get("id") for path, top in self.rule_tops() if self.name(path).startswith("standards/")}
        listed = {}
        for path in self.policies:
            for line in re.findall(r"^Standards: *(.*)$", plain(path.read_text(encoding="utf-8")), re.M):
                for standard in re.findall(r"\bSTD-\d{3}\b", line):
                    listed.setdefault(standard, []).append(path)
        for standard, paths in sorted(listed.items()):
            if standard not in standards:
                self.problem("coverage", paths[0], f"lists {standard}, which doesn't exist")
        for standard in sorted(standards):
            count = len(listed.get(standard, []))
            if count != 1:
                self.problem("coverage", "policies/", f"{standard} must be listed once, and is listed {count} times")

    def registers_check(self):
        """Every ID in risk/ and compliance/ is unique. A blank is allowed, and gets listed."""
        seen = {}
        for path in self.registers:
            for headings, rows in tables(path.read_text(encoding="utf-8")):
                for row in rows:
                    if headings[0] == "ID":
                        if not re.fullmatch(r"[A-Z]{3,4}-\d{2}", row[0]):
                            self.problem("registers", path, f"{row[0]!r} isn't an ID such as RISK-01")
                        elif row[0] in seen:
                            self.problem("registers", path, f"{row[0]} is already used in {self.name(seen[row[0]])}")
                        seen.setdefault(row[0], path)
                    if len(row) != len(headings):
                        self.problem("registers", path, f"the row {row[0]!r} has {len(row)} cells, and the table has {len(headings)}")
                    blank = [heading for heading, cell in zip(headings, row) if not cell]
                    if blank:
                        self.blanks.append((f"{self.name(path)}: {row[0]}", blank))
        for folder in ("risk", "compliance"):
            if not any(self.name(path).startswith(folder + "/") for path in self.registers):
                self.problem("registers", folder + "/", "has no pages")

    def exceptions(self):
        """Each draft exception ends when the register says, and nobody approves their own."""
        register = self.root / "risk/exceptions.md"
        rows = [row for _, rows in tables(register.read_text(encoding="utf-8")) for row in rows] if register.exists() else []
        for row in rows:
            page = self.root / f"risk/exceptions/{row[0].lower()}.md"
            if not page.exists():
                continue
            text = page.read_text(encoding="utf-8")
            owner = re.search(r"^- \*\*Owner:\*\* *(.+)$", text, re.M)
            until = re.search(r"^- \*\*Good until:\*\* *(.+?)(?:, if it’s signed)?$", text, re.M)
            if not until or until[1] not in row[-1]:
                self.problem("exceptions", page, "its Good until doesn't match the register")
            if owner and re.search(rf"the {re.escape(owner[1])} approves", text, re.I):
                self.problem("exceptions", page, "its owner approves it")

    def obligations(self):
        """Each obligation names what covers it, or its gap. Each gap is in the plan."""
        page = self.root / "compliance/obligations.md"
        plan = self.root / "compliance/plan.md"
        # One duty can have a row in more than one table, so put its rows together first.
        duties = {}
        for headings, rows in tables(page.read_text(encoding="utf-8")) if page.exists() else []:
            if "What covers it" in headings or "Gap" in headings:
                for row in rows:
                    duties.setdefault(row[0], {}).update(zip(headings, row))
        planned = plan.read_text(encoding="utf-8") if plan.exists() else None
        for duty, cells in duties.items():
            covers, gap = cells.get("What covers it", "").lower(), cells.get("Gap", "").lower()
            if covers in NOTHING and gap in NOTHING:
                self.problem("obligations", page, f"{duty} names nothing that covers it, and no gap")
            if planned is not None and gap not in NOTHING | {"none in the design"} and f"[{duty}](" not in planned:
                self.problem("obligations", plan, f"{duty} has a gap, and isn't in the plan")
        if not duties:
            self.problem("obligations", "compliance/obligations.md", "has no obligations")

    def evidence(self):
        """Every Evidence column starts with one of the four levels in Assurance 2, or None."""
        for page in self.pages:
            if self.name(page).split("/")[0] not in ("docs", "risk", "compliance"):
                continue
            for headings, rows in tables(page.read_text(encoding="utf-8")):
                # In the first column it's the name of a row, not how far something has got.
                if "Evidence" not in headings[1:]:
                    continue
                column = headings.index("Evidence", 1)
                for row in rows:
                    if len(row) > column and not re.match(rf"(?:{'|'.join(LEVELS)})\b", row[column]):
                        self.problem("evidence", page, f"{row[0]} has the evidence {row[column]!r}, which isn't one of the levels")

    def testing(self):
        """Each standard is on the testing page, with its test or as one that has none."""
        page = self.root / "compliance/testing.md"
        if not page.exists():
            return
        named = set(re.findall(r"\bSTD-\d{3}\b", page.read_text(encoding="utf-8")))
        for path, top in self.rule_tops():
            if top.get("type") == "standard" and top.get("id") not in named:
                self.problem("testing", page, f"doesn't mention {top.get('id')}")

    def designs(self):
        """Each design names an obligation, and the blueprint it uses names it back."""
        for page in self.pages:
            if not self.name(page).startswith("designs/") or page.name == "README.md":
                continue
            text = page.read_text(encoding="utf-8")
            if not re.search(r"\bOBL-\d{2}\b", text):
                self.problem("designs", page, "names no obligation")
            for name in sorted(set(re.findall(r"\.\./blueprints/([a-z-]+\.md)", text))):
                blueprint = self.root / "blueprints" / name
                used = re.search(r"^- \*\*Used by:\*\*(.*)$", blueprint.read_text(encoding="utf-8"), re.M) if blueprint.exists() else None
                if used and f"designs/{page.name}" not in used[1]:
                    self.problem("designs", page, f"uses {name}, which doesn't list it")

    def templates_check(self):
        """Each form names a policy, standard or page that asks for it, and that exists."""
        if not self.templates:
            self.problem("templates", "templates/", "has no forms")
        for path in self.templates:
            text = path.read_text(encoding="utf-8")
            asked = re.search(r"^\|.*\| *Asked for by *\|\s*\n\|[-| :]+\|\s*\n((?:\|.*\| *(?:\n|\Z))+)", text, re.M)
            cells = [row.rstrip(" |").split("|")[-1] for row in asked[1].splitlines()] if asked else []
            if not all("](" in cell for cell in cells):
                cells = []
            goals = [goal for cell in cells for goal in re.findall(r"\[([^\]]*)\]\(<?([^)\s>#]+)", cell)]
            if not goals:
                self.problem("templates", path, "doesn't name what asks for it, with a link")
            for name, target in goals:
                goal = self.resolve(path, target)
                if goal is None or not goal.is_file():
                    self.problem("templates", path, f"{name} asks for it, and doesn't exist")
                    continue
                clause = re.fullmatch(r"POL-\d{3}\.(\d+)", name)
                if clause and not re.search(rf"^{clause[1]}\. ", goal.read_text(encoding="utf-8"), re.M):
                    self.problem("templates", path, f"{name} asks for it, and that policy has no clause {clause[1]}")

    def headings(self):
        """No numbered heading on a docs/ page has gone or changed, going by scripts/headings.txt."""
        kept = self.root / HEADINGS
        listed = kept.read_text(encoding="utf-8").splitlines() if kept.exists() else []
        if not listed:
            self.problem("headings", HEADINGS, "is missing or empty")
        now = []
        for page in self.pages:
            if self.name(page).startswith("docs/"):
                text = re.sub(r"^```.*?^```", "", page.read_text(encoding="utf-8"), flags=re.S | re.M)
                now += [f"{self.name(page)}: {plain(h)}" for h in re.findall(r"^#{2,6} (\d+(?:\.\d+)*\.? .+?)\s*$", text, re.M)]
        for line in listed:
            if line not in now:
                self.problem("headings", line.split(": ")[0], f"the heading {line.partition(': ')[2]!r} has gone or changed")
        for line in now:
            if line not in listed:
                self.problem("headings", line.split(": ")[0], f"the heading {line.partition(': ')[2]!r} is new, so add it to {HEADINGS}")

    def links(self):
        """Every link to another file works, and so does the section it points to."""
        for page in self.pages:
            text = without_code(page.read_text(encoding="utf-8"))
            targets = re.findall(r"(?<!!)\[(?:[^\[\]]|!?\[[^\]]*\](?:\([^)]*\))?)*\]\(<?([^)\s>]+)", text)
            targets += re.findall(r"""<a\s[^>]*\bhref=["']([^"']+)""", text)
            targets += re.findall(r"^\[[^\]]+\]:\s*(\S+)", text, re.M)
            for target in targets:
                if re.match(r"[a-z][a-z0-9+.-]*:|//", target, re.I):
                    continue
                file, _, anchor = target.partition("#")
                goal = self.resolve(page, file) if file else page
                if goal is None or not goal.exists():
                    self.problem("links", page, f"link to {target} is broken")
                elif anchor and goal.suffix == ".md" and anchor not in anchors(goal.read_text(encoding="utf-8")):
                    self.problem("links", page, f"link to {target} is broken: no such section")

    def images(self):
        """Every image a page shows is in the repo with alt text, and every file in docs/images/ is shown."""
        shown = set()
        for page in self.pages:
            text = without_code(page.read_text(encoding="utf-8"))
            found = [(src, alt) for alt, src in re.findall(r"!\[([^\]]*)\]\(<?([^)\s>]+)", text)]
            for tag in re.findall(r"<img\b[^>]*>", text):
                values = dict(re.findall(r"""\b(src|alt)=["']([^"']*)""", tag))
                found.append((values.get("src", ""), values.get("alt", "")))
            for src, alt in found:
                badge = page.name == "README.md" and src.startswith("https://")
                goal = None if re.match(r"[a-z]+:", src, re.I) else self.resolve(page, src)
                if not badge and (goal is None or not goal.is_file()):
                    self.problem("images", page, f"image {src} isn't in the repo")
                if not alt.strip():
                    self.problem("images", page, f"image {src} has no alt text")
                shown.add(goal)
        for path in self.files:
            if self.name(path).startswith("docs/images/") and path not in shown:
                self.problem("images", path, "isn't shown on any page")

    def made_up(self):
        """No keys, and nothing that looks like a real customer's details."""
        for path in self.files:
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for number, line in enumerate(text.splitlines(), 1):
                where = f"{self.name(path)}:{number}"
                for what, pattern in SECRETS.items():
                    if re.search(pattern, line):
                        self.problem("made-up", where, f"looks like {what}")
                for email in re.findall(EMAIL, line):
                    if not re.search(r"@(?:[\w-]+\.)*example(?:\.|$)", email):
                        self.problem("made-up", where, "has an email address")
                if re.search(PHONE, line):
                    self.problem("made-up", where, "has a phone number")
                if any(luhn(re.sub(r"\D", "", card)) for card in re.findall(CARD, line)):
                    self.problem("made-up", where, "has a payment card number")

    def rule_tops(self):
        for path in self.rules:
            if path.suffix == ".md":
                yield path, dict(front_matter(path.read_text(encoding="utf-8"))[0] or [])

    def resolve(self, page, target):
        """The file a link points to, or None if it leaves the repo."""
        goal = (self.root / target.lstrip("/") if target.startswith("/") else page.parent / target).resolve()
        return goal if goal.is_relative_to(self.root) else None


CHECKS = {
    "parts": Repo.parts,
    "kind": Repo.kind,
    "owner": Repo.owner,
    "ids": Repo.ids,
    "requirements": Repo.requirements,
    "systems": Repo.systems_check,
    "costs": Repo.costs_check,
    "decisions": Repo.decisions_check,
    "policies": Repo.policies_check,
    "coverage": Repo.coverage,
    "registers": Repo.registers_check,
    "exceptions": Repo.exceptions,
    "obligations": Repo.obligations,
    "evidence": Repo.evidence,
    "testing": Repo.testing,
    "designs": Repo.designs,
    "templates": Repo.templates_check,
    "headings": Repo.headings,
    "links": Repo.links,
    "images": Repo.images,
    "made-up": Repo.made_up,
}


def main():
    parser = argparse.ArgumentParser(description="Checks every file in this repo.")
    parser.add_argument("--root", default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--only", nargs="+", choices=CHECKS, default=list(CHECKS))
    args = parser.parse_args()

    repo = Repo(args.root)
    for name in args.only:
        CHECKS[name](repo)
    for check, where, what in repo.problems:
        print(f"{check}: {where}: {what}")
    if repo.blanks:
        print("Blanks, which are allowed:")
        for name, blank in repo.blanks:
            print(f"  {name}: {', '.join(blank)}")
    print(f"{len(repo.rules)} rules, {len(repo.systems)} systems, {len(repo.decisions)} decisions, {len(repo.policies)} policies, {len(repo.templates)} forms. "
          f"{len(repo.problems)} problem{'' if len(repo.problems) == 1 else 's'}.")
    return 1 if repo.problems else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Tests check.py: the good sample passes, and each broken one fails for the right reason.

    python3 scripts/test_check.py

Each folder in samples/broken/ is laid over samples/good/, so it holds only the
files that differ. Two samples are made here instead: a key, because a scanner
would flag one in the repo, and a reused ID, because it needs a Git history.
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAMPLES = HERE / "samples"

# Folder in samples/broken/: (check that must catch it, words it must say)
BROKEN = {
    "parts": ("parts", "needs one Fails line, and has 0"),
    "kind": ("kind", "type is 'pattern'"),
    "owner": ("owner", "owner 'The office dog'"),
    "ids": ("ids", "STD-002 is already used by"),
    "ids-file-name": ("ids", "file name should be std-003, then one or two words"),
    "requirements": ("requirements", "REQ-10 names STD-099, which doesn't exist"),
    "requirements-none": ("requirements", "REQ-10 has no rule"),
    "requirements-need": ("requirements", "the need 'Bounded' has no requirement"),
    "systems": ("systems", "top lines must be"),
    "systems-cost": ("systems", "yearly-cost must be whole dollars"),
    "systems-date": ("systems", "end-of-life must be a day"),
    "systems-plan": ("systems", "plan must be keep, replace or retire"),
    "systems-list": ("systems", "front-door: Plan doesn't match its file"),
    "costs": ("costs", "Total is A$1,300, and the pages add up to A$1,200"),
    "decisions": ("decisions", "must start with"),
    "decisions-closed": ("decisions", "DEC-01 is closed, so no other record can use it"),
    "policies": ("policies", "must have Purpose, Covers"),
    "policies-approved": ("policies", "has no approval date"),
    "policies-file-name": ("policies", "file name should be pol-002, then one or two words"),
    "coverage": ("coverage", "STD-002 must be listed once, and is listed 0 times"),
    "coverage-twice": ("coverage", "STD-002 must be listed once, and is listed 2 times"),
    "registers": ("registers", "RISK-01 is already used"),
    "exceptions": ("exceptions", "its Good until doesn't match the register"),
    "exceptions-owner": ("exceptions", "its owner approves it"),
    "obligations": ("obligations", "OBL-02 names nothing that covers it, and no gap"),
    "obligations-plan": ("obligations", "OBL-02 has a gap, and isn't in the plan"),
    "evidence": ("evidence", "OBL-01 has the evidence 'Looks fine'"),
    "testing": ("testing", "doesn't mention STD-002"),
    "designs": ("designs", "names no obligation"),
    "designs-blueprint": ("designs", "uses door.md, which doesn't list it"),
    "templates": ("templates", "doesn't name what asks for it"),
    "templates-clause": ("templates", "has no clause 9"),
    "headings": ("headings", "has gone or changed"),
    "links": ("links", "std-009-gone.md is broken"),
    "links-section": ("links", "no such section"),
    "images": ("images", "has no alt text"),
    "images-unused": ("images", "isn't shown on any page"),
    "made-up": ("made-up", "has an email address"),
}


def check(folder):
    done = subprocess.run([sys.executable, HERE / "check.py", "--root", folder], capture_output=True, text=True, encoding="utf-8")
    known = {check for check, _ in BROKEN.values()}
    return done.returncode, [line for line in done.stdout.splitlines() if line.split(":")[0] in known], done.stdout + done.stderr


def copy_good(folder):
    shutil.copytree(SAMPLES / "good", folder, dirs_exist_ok=True)


def git(folder, *args):
    subprocess.run(["git", "-C", folder, "-c", "user.name=Sample", "-c", "user.email=sample@example.com",
                    "-c", "commit.gpgsign=false", *args], check=True, capture_output=True)


def retired_id(folder):
    """STD-002 is deleted, then a different rule takes its number."""
    git(folder, "init")
    git(folder, "add", ".")
    git(folder, "commit", "-m", "good")
    old = folder / "standards/std-002-lights-off.md"
    text = old.read_text(encoding="utf-8")
    old.unlink()
    git(folder, "commit", "-am", "delete a rule")
    (folder / "standards/std-002-fans-off.md").write_text(text.replace("Lights are off", "Fans are off"), encoding="utf-8")


def key(folder):
    page = folder / "README.md"
    page.write_text(page.read_text(encoding="utf-8") + "\nAKIA" + "ABCDEFGH23456789\n", encoding="utf-8")


def main():
    missing = {p.name for p in (SAMPLES / "broken").iterdir()} ^ set(BROKEN)
    failed = [f"samples/broken/ and this list don't match: {', '.join(sorted(missing))}"] if missing else []

    def expect(label, change, want):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp).resolve()
            copy_good(folder)
            change(folder)
            code, problems, output = check(folder)
        if want is None:
            ok = code == 0 and not problems
        else:
            # Only the named check may complain, and only for the named reason.
            ok = code == 1 and bool(problems) and all(p.startswith(want[0] + ": ") and want[1] in p for p in problems)
        print(f"{'ok  ' if ok else 'FAIL'} {label}")
        if not ok:
            failed.append(f"{label}\n{output}")

    expect("the good sample passes", lambda folder: None, None)
    for name, want in BROKEN.items():
        expect(f"{name} is caught", lambda folder: shutil.copytree(SAMPLES / "broken" / name, folder, dirs_exist_ok=True), want)
    expect("a key is caught", key, ("made-up", "looks like an AWS access key"))
    expect("a reused ID is caught", retired_id, ("ids", "STD-002 was used by"))

    for problem in failed:
        print("\n" + problem)
    print(f"\n{len(BROKEN) + 3 - len(failed)} of {len(BROKEN) + 3} passed.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

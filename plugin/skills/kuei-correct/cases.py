#!/usr/bin/env python3
"""Run a project's eval cases: reproduce each mistake, sort cases into classes by what fixes them, and
count recurrence.

A case is a folder evals/cases/<id>-<name>/ with:
  case.md    a header of `key: value` lines (id, title, source, observed, role, kind, caught_by, class,
             guard), then what happened, in prose
  fixture/   the smallest state that reproduces the mistake
  check.py   run as `python3 check.py <folder>`: exits 1 while the mistake is in <folder>, 0 once it is not

Run from the repository root:

    python3 cases.py check                  # every case still reproduces its mistake on its own fixture
    python3 cases.py classify --guard CMD   # which artifact cases a proposed check catches
    python3 cases.py classify --fix CMD     # which artifact cases a proposed correction clears
    python3 cases.py recurrence             # per class: its cases, its guard, and cases seen since the guard

CMD is a shell command run inside a copy of each case's fixture. A guard catches a case when it exits
non-zero there. A fix clears a case when the case's check fails before CMD runs and passes after. Cases
that one guard catches, or one fix clears, are one class: the test is what fixes them, not how they read.
Only artifact cases run here; a behavior case needs a model to replay its role.

Standard library only; Python 3.9.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FIELDS = ("id", "title", "source", "observed", "role", "kind", "caught_by", "class", "guard")
GUARD_DATE = re.compile(r"\((\d{4}-\d{2}-\d{2})\)\s*$")


def header(text):
    """The `key: value` lines at the top of case.md, until the first line that is not one."""
    found = {}
    for line in text.splitlines():
        match = re.match(r"^([a-z_]+):\s*(.*?)\s*$", line)
        if not match:
            if line.strip():
                break
            continue
        value = match.group(2)
        found[match.group(1)] = None if value in ("", "null", "none") else value
    return found


def load(root):
    """Every case under root, as dicts with the header fields and the folder."""
    cases = []
    for folder in sorted(p for p in root.glob("*") if p.is_dir()):
        if not (folder / "case.md").is_file():
            continue
        case = {key: None for key in FIELDS}
        case.update(header((folder / "case.md").read_text(encoding="utf-8")))
        case["folder"] = folder
        cases.append(case)
    return cases


def check(case, target):
    """The case's check on target: True when the mistake is there (exit 1), False when not (exit 0)."""
    result = subprocess.run([sys.executable, str(case["folder"] / "check.py"), str(target)],
                            cwd=case["folder"], capture_output=True, text=True)
    if result.returncode not in (0, 1):
        raise RuntimeError(f"{case['folder'].name}/check.py exited {result.returncode}: {result.stderr.strip()[:200]}")
    return result.returncode == 1


def in_copy(case, command):
    """Run command in a copy of the case's fixture; return (exit code, the copy). The caller removes it."""
    copy = Path(tempfile.mkdtemp(prefix="case-")) / "fixture"
    shutil.copytree(case["folder"] / "fixture", copy)
    code = subprocess.run(command, shell=True, cwd=copy, capture_output=True, text=True).returncode
    return code, copy


def run_check(cases):
    problems = []
    for case in cases:
        if not (case["folder"] / "check.py").is_file():
            problems.append(f"{case['folder'].name}: no check.py")
        elif case.get("kind") == "artifact" and not check(case, case["folder"] / "fixture"):
            problems.append(f"{case['folder'].name}: its check passes on its own fixture, so it no longer shows the mistake")
    return {"cases": len(cases), "problems": problems}


def classify(cases, guard=None, fix=None):
    """The artifact cases a guard catches, or a fix clears."""
    covered, missed = [], []
    for case in (c for c in cases if c.get("kind") == "artifact"):
        code, copy = in_copy(case, guard or fix)
        try:
            hit = code != 0 if guard else (check(case, case["folder"] / "fixture") and not check(case, copy))
        finally:
            shutil.rmtree(copy.parent, ignore_errors=True)
        (covered if hit else missed).append(case["id"] or case["folder"].name)
    return {"covered": covered, "missed": missed, "one_class": len(covered) >= 2}


def recurrence(cases):
    """Per class: its cases, its guard and the date it was set, and the cases observed after that date.

    A case seen after its class was guarded means the guard has a hole: read this before proposing
    anything new for the class."""
    classes = {}
    for case in cases:
        if not case.get("class"):
            continue
        entry = classes.setdefault(case["class"], {"cases": [], "guard": None, "guarded_on": None, "since_guard": []})
        entry["cases"].append(case["id"])
        if case.get("guard"):
            entry["guard"] = GUARD_DATE.sub("", case["guard"]).strip()
            day = GUARD_DATE.search(case["guard"])
            if day and (entry["guarded_on"] is None or day.group(1) < entry["guarded_on"]):
                entry["guarded_on"] = day.group(1)
    for case in cases:
        entry = classes.get(case.get("class"))
        if entry and entry["guarded_on"] and (case.get("observed") or "") > entry["guarded_on"]:
            entry["since_guard"].append(case["id"])
    return classes


def main(argv):
    parser = argparse.ArgumentParser(description="Run a project's eval cases.")
    parser.add_argument("--root", default="evals/cases", help="the folder that holds the cases")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check")
    which = sub.add_parser("classify").add_mutually_exclusive_group(required=True)
    which.add_argument("--guard")
    which.add_argument("--fix")
    sub.add_parser("recurrence")
    args = parser.parse_args(argv)
    cases = load(Path(args.root))
    if args.command == "check":
        out = run_check(cases)
    elif args.command == "classify":
        out = classify(cases, args.guard, args.fix)
    else:
        out = recurrence(cases)
    print(json.dumps(out, indent=2))
    return 1 if args.command == "check" and out["problems"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

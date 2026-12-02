#!/usr/bin/env python3
"""Parse the question bank in a verdict or Ready comment.

    python3 question_bank.py <file>                    # the questions as JSON; exit 1 with the problems
    python3 question_bank.py --questions-only <file>   # id, target and question only: nothing of the answer

The writers are dev-verify (references/verdict.md, "Questions") and the builder's card; rs-review and
rs-tell-me-about read with this. The format, in short: a `### Questions` section of `#### <main or T-nn>.Q<n>`
headings, each followed by the lines Role, Target, Risk, Concept, Kind, Question, Answer and Evidence, in
that order, as `- Key: value`. It is the one definition both sides share. Standard library only; Python 3.9.
"""
import json
import re
import sys

KEYS = ("Role", "Target", "Risk", "Concept", "Kind", "Question", "Answer", "Evidence")
KINDS = ("predict", "explain", "decide")
ID = re.compile(r"^(main|T-\d+)\.Q[1-9]\d*$")
ROLE = re.compile(r"^(verifier|builder T-\d+)$")
TARGET = re.compile(r"^(Guarantee|Holds if|Not covered|Decision: .+)$")
RISK = ("low", "medium", "high")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")


def section(text):
    """The lines of the `### Questions` section, or None when there is none."""
    lines, start = text.splitlines(), None
    for i, line in enumerate(lines):
        match = HEADING.match(line)
        if start is None:
            if match and len(match.group(1)) == 3 and match.group(2) == "Questions":
                start = i + 1
        elif match and len(match.group(1)) <= 3:
            return lines[start:i]
    return None if start is None else lines[start:]


def parse(text):
    """(questions, problems). No section at all is no questions and no problem."""
    body = section(text)
    if body is None:
        return [], []
    questions, problems, current, fence = [], [], None, False
    for n, line in enumerate(body, 1):
        if line.strip().startswith("```"):
            fence = not fence
            if current is not None:
                current["evidence_block"].append(line)
            continue
        if fence:
            if current is None:
                problems.append(f"line {n}: a fenced block before any question")
            else:
                current["evidence_block"].append(line)
            continue
        match = HEADING.match(line)
        if match and len(match.group(1)) == 4:
            current = {"id": match.group(2), "fields": {}, "order": [], "evidence_block": []}
            questions.append(current)
            continue
        if not line.strip():
            continue
        field = re.match(r"^- ([A-Za-z ]+?): (.+)$", line)
        if current is None or not field:
            problems.append(f"line {n}: '{line.strip()[:60]}' is not part of a question")
            continue
        key, value = field.group(1), field.group(2).strip()
        if current["evidence_block"]:
            problems.append(f"{current['id']}: '{key}' comes after the evidence block")
        current["order"].append(key)
        current["fields"][key] = value
    if fence:
        problems.append("a fenced block is not closed")

    out, seen = [], set()
    for q in questions:
        qid, fields = q["id"], q["fields"]
        if not ID.match(qid):
            problems.append(f"'{qid}': an id is <main or T-nn>.Q<n>")
        if qid in seen:
            problems.append(f"'{qid}' is used twice")
        seen.add(qid)
        if q["order"] != list(KEYS):
            problems.append(f"{qid}: the lines must be exactly {', '.join(KEYS)}, in that order")
            continue
        if not ROLE.match(fields["Role"]):
            problems.append(f"{qid}: Role is 'verifier' or 'builder T-<nn>'")
        if not TARGET.match(fields["Target"]):
            problems.append(f"{qid}: Target is Guarantee, Holds if, Not covered or 'Decision: ...'")
        if fields["Risk"] not in RISK:
            problems.append(f"{qid}: Risk is low, medium or high")
        if fields["Kind"] not in KINDS:
            problems.append(f"{qid}: Kind is predict, explain or decide")
        if qid.startswith("main.") and fields["Role"] != "verifier":
            problems.append(f"{qid}: a main.Q id belongs to the verifier")
        if qid.startswith("T-") and fields["Role"] != f"builder {qid.split('.')[0]}":
            problems.append(f"{qid}: a T-nn id belongs to that ticket's builder")
        evidence = fields["Evidence"]
        if not ("`" in evidence or re.search(r"[\w./-]+:\d+", evidence)):
            problems.append(f"{qid}: Evidence is a command and its output, or a file:line")
        out.append({"id": qid, "role": fields["Role"], "target": fields["Target"], "risk": fields["Risk"],
                    "concept": fields["Concept"], "kind": fields["Kind"], "question": fields["Question"], "answer": fields["Answer"], "evidence": evidence,
                    "evidence_block": "\n".join(q["evidence_block"]) or None})
    return out, problems


def hidden(questions):
    """What may be shown before the owner answers: the answer, the evidence and the role that knew them are left out."""
    return [{"id": q["id"], "target": q["target"], "risk": q["risk"], "concept": q["concept"], "kind": q["kind"],
             "question": q["question"]} for q in questions]


def main(argv):
    args = list(argv)
    only = "--questions-only" in args
    if only:
        args.remove("--questions-only")
    if len(args) != 1:
        print("usage: question_bank.py [--questions-only] <file>", file=sys.stderr)
        return 2
    with open(args[0], encoding="utf-8") as handle:
        questions, problems = parse(handle.read())
    if problems:
        print("\n".join(problems))
        return 1
    print(json.dumps(hidden(questions) if only else questions, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

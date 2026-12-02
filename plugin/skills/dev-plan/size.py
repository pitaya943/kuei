#!/usr/bin/env python3
"""Estimate how many tokens a ticket's builder will read, before the ticket is handed over.

Run from the repository root:

  python3 <this skill's folder>/size.py --slug <slug> [--pitfall P-001 ...] [--test-output 5000]
      [--read <path> ...] [--change <path> ...]

--read     files the builder will read to do the ticket (code it calls, tests beside it, spec areas)
--change   files the builder will change; each counts twice, since it is read and then written or diffed
--pitfall  the ids on the ticket's Pitfalls: line
--test-output  tokens of test and command output the builder will see (default 5000)

The estimate is the builder's start (its role card, every-agent.md, dev-principles, dev-prove, the CLAUDE.md
section, the brief, design.md and the attached pitfall entries), plus the ticket's own reading and changes,
plus the test output, all times MARGIN for the turns, tool calls and rereads a session adds. Tokens are
counted from characters (CHARS_PER_TOKEN), so the number is an estimate, not a bill.

It only warns: over INIT_LIMIT at the start, or over TICKET_LIMIT in total, it prints a Note: line and
still exits 0. Splitting the ticket is the plan's decision. A path that does not exist yet counts as 0 and
is listed, so a file the ticket creates is not mistaken for a missing one.
"""

import argparse
import sys
from pathlib import Path

# Characters per token for English prose, Markdown and code. Lower means more tokens; 3.6 is on the
# cautious side of the usual 3.5 to 4, so an estimate errs toward too many tokens rather than too few.
CHARS_PER_TOKEN = 3.6
MARGIN = 1.5
INIT_LIMIT = 30_000
TICKET_LIMIT = 100_000

SKILLS = Path(__file__).resolve().parent.parent
# What the builder's card tells it to read before it starts, from the skills themselves.
BUILDER_SKILL_FILES = [
    "kuei/every-agent.md",
    "kuei/roles/builder.md",
    "dev-principles/SKILL.md",
    "dev-prove/SKILL.md",
    "kuei/references/trail.md",
]


def tokens(text):
    return round(len(text) / CHARS_PER_TOKEN)


def read(path):
    """The file's text, or None when it does not exist."""
    try:
        return Path(path).read_text(encoding="utf-8", errors="replace")
    except (FileNotFoundError, IsADirectoryError):
        return None


def claude_section(text):
    """The `## kuei` section of CLAUDE.md or AGENTS.md: the part the harness adds to every session."""
    if text is None:
        return ""
    lines, keep = text.splitlines(keepends=True), []
    for line in lines:
        if line.startswith("## "):
            if keep:
                break
            if line.strip() == "## kuei":
                keep.append(line)
        elif keep:
            keep.append(line)
    return "".join(keep)


def builder_init(root, slug, pitfalls=(), skills=SKILLS):
    """[(label, text or None)] for what a builder reads before it starts."""
    root = Path(root)
    files = [(f"skill {name}", read(skills / name)) for name in BUILDER_SKILL_FILES]
    memory = read(root / "CLAUDE.md") or read(root / "AGENTS.md")
    files.append(("CLAUDE.md kuei section", claude_section(memory) or None))
    folder = root / "docs/tasks" / slug
    files.append((f"docs/tasks/{slug}/brief.md", read(folder / "brief.md")))
    design = read(folder / "design.md")
    if design is not None:
        files.append((f"docs/tasks/{slug}/design.md", design))
    for pid in pitfalls:
        files.append((f".kuei/pitfalls/{pid}.md", read(root / ".kuei/pitfalls" / f"{pid}.md")))
    return files


def estimate(root, slug, reads=(), changes=(), pitfalls=(), test_output=5000, skills=SKILLS):
    """The estimate as a dict, so a script can use it as well as a person."""
    root = Path(root)
    init = builder_init(root, slug, pitfalls, skills)
    work = [(p, read(root / p), 1) for p in reads] + [(p, read(root / p), 2) for p in changes]
    init_tokens = sum(tokens(t) for _, t in init if t is not None)
    work_tokens = sum(tokens(t) * times for _, t, times in work if t is not None)
    total = round((init_tokens + work_tokens + test_output) * MARGIN)
    notes = []
    if init_tokens > INIT_LIMIT:
        notes.append(f"Note: the builder's start is about {init_tokens} tokens, over {INIT_LIMIT}, "
                     "so it begins with less room for the work. Attach fewer pitfalls or shorten the brief "
                     "and design. (skip: keep it and say why in the trail)")
    if total > TICKET_LIMIT:
        notes.append(f"Note: this ticket is about {total} tokens, over {TICKET_LIMIT}, and a builder "
                     "that fills its context loses track of what it read early. Split it where a part can "
                     "be verified on its own. (skip: keep it and say why in the trail)")
    return {
        "init": [(label, None if t is None else tokens(t)) for label, t in init],
        "work": [(p, None if t is None else tokens(t) * times) for p, t, times in work],
        "init_tokens": init_tokens,
        "work_tokens": work_tokens,
        "test_output": test_output,
        "total": total,
        "notes": notes,
    }


def report(result):
    out = ["Start (what the builder reads first):"]
    for label, n in result["init"]:
        out.append(f"  {label:44} {'missing' if n is None else n:>8}")
    out.append(f"  {'start':44} {result['init_tokens']:>8}")
    if result["work"]:
        out.append("The ticket's own files (changed files count twice):")
        for path, n in result["work"]:
            out.append(f"  {path:44} {'not yet' if n is None else n:>8}")
    out.append(f"  {'files':44} {result['work_tokens']:>8}")
    out.append(f"  {'test output':44} {result['test_output']:>8}")
    out.append(f"Estimate (x{MARGIN}): about {result['total']} tokens; limits {INIT_LIMIT} at the start, "
               f"{TICKET_LIMIT} in all")
    out.extend(result["notes"])
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Estimate the tokens a ticket's builder will read.")
    parser.add_argument("--slug", required=True)
    parser.add_argument("--read", nargs="*", default=[])
    parser.add_argument("--change", nargs="*", default=[])
    parser.add_argument("--pitfall", nargs="*", default=[])
    parser.add_argument("--test-output", type=int, default=5000)
    args = parser.parse_args(argv)
    print(report(estimate(".", args.slug, args.read, args.change, args.pitfall, args.test_output)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

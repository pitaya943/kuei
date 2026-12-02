#!/usr/bin/env python3
"""Where the project stands, computed from git: which task is open, whether its brief is approved,
which tickets have landed, how many fix rounds are used, which task the roadmap names next, where each
pitfall stands, and for research, which reviews are due and which merged tasks nobody has studied.

Run from the root of the project's repository:

    python3 <this skill's folder>/state.py [slug]

It prints one JSON object and changes nothing. Trust it over your memory: it is recomputed from the
repository every time. It reads git only, so it cannot see GitHub: verdicts, the tracking issue and
the owner's comments are for your GitHub tools. That includes who you act as.

`problems` lists what must not be worked past; the exit status is 1 when it is not empty. Each check
says, in a comment, the failure it grew from or what it protects.
`warnings` are the brief's shape, a trail GitHub cannot show as a table, and a newer release of the
skills than the repository carries: the owner approved the brief as it is, and an upgrade is the owner's
call, so they never stop a run.

Standard library only; Python 3.9.
"""

import json
import os
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

BRIEF_HEADINGS = ["Goal", "Out of scope", "Scenarios", "How to try it", "Critical areas", "Assumptions"]
ABSOLUTE = re.compile(r"\b(all|any|every|always|never|wherever|no matter)\b", re.I)
ROADMAP = "docs/roadmap.json"
# "pr" is written "#<n>"; a bare number is taken too, since stopping a chain over the form of a value that
# names the same pull request costs more than it protects.
ROADMAP_FIELDS = {"slug": str, "goal": str, "depends_on": list, "pr": (str, int, type(None)), "done": bool}


def git(*args):
    """Run git; return its stdout, or None when it fails."""
    result = subprocess.run(["git", *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None


def read_config(text):
    """The flat `key: value` lines of config.yml."""
    config = {}
    for line in text.splitlines():
        match = re.match(r"^([A-Za-z_]+):\s*([^#]*)", line)
        if match:
            config[match.group(1)] = match.group(2).strip().strip("\"'")
    return config


def trail_cells(trail, token, argument):
    """The argument after the token on each trail row, in order.

    A row records a token in one cell that is exactly '<token> <argument>', or, when a model split
    them, in a cell that is exactly the token followed later by a cell that is the argument (models
    have written both). A token inside prose ("the earlier brief-approved 1a2b3c4 is superseded")
    is not a record: reading it would take an old commit for the current one."""
    whole = re.compile(rf"^{re.escape(token)}\s+({argument})$")
    alone = re.compile(rf"^(?:{argument})$")
    found = []
    for row in trail.splitlines():
        cells = [c.strip() for c in row.split("\t")]
        for i, cell in enumerate(cells):
            match = whole.match(cell)
            if match:
                found.append(match.group(1))
                break
            if cell == token:
                later = next((c for c in cells[i + 1:] if alone.match(c)), None)
                if later:
                    found.append(later)
                break
    return found


def trail_warnings(trail):
    """Rows with a double quote. GitHub shows a .tsv as a table only when it parses as strict CSV,
    where a quote inside an unquoted cell is an error, so one such row turns the whole trail back into
    plain text. Grew from: trails that quoted the owner's words and showed as text."""
    rows = [n for n, row in enumerate(trail.splitlines(), 1) if '"' in row]
    if not rows:
        return []
    return [f"trail.tsv line {', '.join(map(str, rows[:5]))}{' ...' if len(rows) > 5 else ''} has a double "
            "quote, so GitHub shows the file as text, not a table -> quote with ' or 「」 instead"]


def brief_warnings(brief):
    """The brief's shape. Grew from: the headings the other skills read, and a scenario that
    promised more than a finite check could show."""
    warnings, lines = [], brief.splitlines()
    heads = [(i, len(m.group(1)), m.group(2)) for i, line in enumerate(lines) if (m := re.match(r"^(#{1,4})\s+(.+?)\s*$", line))]
    body = {}
    for n, (start, level, name) in enumerate(heads):
        end = next((i for i, lv, _ in heads[n + 1:] if lv <= level), len(lines))
        body.setdefault(name.lower(), "\n".join(lines[start + 1:end]))
    for name in BRIEF_HEADINGS:
        text = next((t for h, t in body.items() if h.startswith(name.lower())), None)
        if text is None or not text.strip():
            warnings.append(f"brief: '{name}' is {'missing' if text is None else 'empty'}")
    scenarios = next((t for h, t in body.items() if h.startswith("scenarios")), "")
    if scenarios.strip() and (not re.search(r"\bS-\d+", scenarios)
                              or not all(w in scenarios.lower() for w in ("given", "when", "then"))):
        warnings.append("brief: scenarios are clearest numbered S-1, S-2, ... as Given / When / Then")
    for line in scenarios.splitlines():
        if ABSOLUTE.search(line) and re.search(r"\bthen\b", line, re.I):
            warnings.append(f"brief: '{line.strip()[:80]}' -> does a finite check really show this?")
    return warnings


def roadmap(text):
    """(tasks, problems) for docs/roadmap.json: {"tasks": [{slug, goal, depends_on, pr, done}, ...]}.
    A new session must compute the next task, not guess it."""
    try:
        tasks = json.loads(text)["tasks"]
        assert isinstance(tasks, list)
    except (ValueError, KeyError, TypeError, AssertionError):
        return [], [f"{ROADMAP} is not an object with a list 'tasks'"]
    problems, slugs = [], []
    for n, task in enumerate(tasks):
        if not isinstance(task, dict):
            problems.append(f"{ROADMAP}: entry {n + 1} is not an object")
            continue
        for field, kind in ROADMAP_FIELDS.items():
            value = task.get(field)
            if not isinstance(value, kind) or (field == "pr" and isinstance(value, bool)):
                wanted = '"#<n>" or null' if field == "pr" else kind.__name__
                problems.append(f"{ROADMAP}: entry {n + 1} needs '{field}' ({wanted})")
        slugs.append(task.get("slug"))
    if problems:
        return [], problems
    deps = {t["slug"]: t["depends_on"] for t in tasks}
    if len(deps) != len(tasks):
        problems.append(f"{ROADMAP}: a slug is listed twice")
    for task in tasks:
        unknown = [d for d in task["depends_on"] if d not in deps]
        if unknown:
            problems.append(f"{ROADMAP}: '{task['slug']}' depends on unknown {', '.join(unknown)}")
        if task["done"] and not task["pr"]:
            problems.append(f"{ROADMAP}: '{task['slug']}' is done but names no pull request")
    seen, path = set(), []

    def cycle(slug):
        if slug in path:
            return path[path.index(slug):] + [slug]
        if slug in seen or slug not in deps:
            return None
        seen.add(slug)
        path.append(slug)
        found = next((c for d in deps[slug] if (c := cycle(d))), None)
        path.pop()
        return found

    loop = next((c for s in deps if (c := cycle(s))), None)
    if loop:
        problems.append(f"{ROADMAP}: the dependencies loop: {' -> '.join(loop)}")
    return (tasks if not problems else []), problems


def next_task(tasks):
    """The first task not done whose dependencies are all done."""
    done = {t["slug"] for t in tasks if t["done"]}
    return next((t["slug"] for t in tasks if not t["done"] and set(t["depends_on"]) <= done), None)


# What GitHub cannot stop when the agent acts as the owner, as the owner's own repository showed:
# in a cloud session the Claude GitHub proxy refuses settings, ruleset, branch-deletion and tag writes,
# and the ruleset refuses pushes to main and force pushes, but the owner's bypass lets a pull request merge.
RISK_CLOUD = ("single-account mode: this session acts as the owner, so GitHub cannot stop it merging a pull "
              "request into main; a merge can be reverted, and the cloud session's GitHub proxy refuses changes "
              "to settings, rulesets and branches")
RISK_LOCAL = ("single-account mode in a local session: the agent holds the owner's admin rights, so GitHub cannot "
              "stop it merging into main, changing settings or rulesets, or deleting the repository")


PITFALLS = ".kuei/pitfalls"
DORMANT_AFTER = 5  # passing exposures without a recurrence; a first guess, tuned by recurrence


def table(text):
    """The rows of the first markdown table in text, as dicts keyed by its lowercased header cells."""
    rows, header = [], None
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            if header:
                break
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = [c.lower() for c in cells]
        elif not all(set(c) <= set("-: ") for c in cells):
            rows.append(dict(zip(header, cells)))
    return rows


def attached(head):
    """(pitfall id, date) for each done ticket on the default branch that carries it.

    A ticket is its own file with a `Pitfalls:` line, or a row of a table in plan.md with a Pitfalls
    column; the date is when the file last changed there."""
    found = []
    paths = (git("ls-tree", "-r", "--name-only", head, "docs/tasks") or "").splitlines()
    for path in paths:
        is_ticket = re.match(r"docs/tasks/[^/]+/tickets/[^/]+\.md$", path)
        if not (is_ticket or re.match(r"docs/tasks/[^/]+/plan\.md$", path)):
            continue
        text = git("show", f"{head}:{path}") or ""
        day = git("log", "-1", "--format=%cs", head, "--", path) or ""
        if is_ticket:
            status = re.search(r"^Status:\s*(\w+)", text, re.M)
            ids = re.search(r"^Pitfalls:(.*)$", text, re.M)
            if status and status.group(1).lower() == "done" and ids:
                found += [(i, day) for i in re.findall(r"P-\d+", ids.group(1))]
        else:
            for row in table(text):
                if row.get("status", "").lower() == "done":
                    found += [(i, day) for i in re.findall(r"P-\d+", row.get("pitfalls", ""))]
    return found


def pitfalls(head):
    """Each pitfall's lifecycle, computed from git, keyed by id.

    The index stores the owner-facing state (active, due, guarded, retired); this adds what only
    counting shows: how many times it was seen (its `Seen:` lines), when last, and its exposures,
    the done tickets it was attached to since then. Grew from: one pitfalls file that every agent read
    in full, capped at 30 entries, while having read a pitfall did not stop it recurring.
    An active entry exposed DORMANT_AFTER times without recurring is dormant, so planning stops
    attaching it; a new `Seen:` line moves `last_seen` on and makes it active again."""
    index = git("show", f"{head}:{PITFALLS}/INDEX.md")
    if index is None:
        return {}, []
    out, warnings = {}, []
    exposures = attached(head)
    for row in table(index):
        pid = row.get("id", "")
        if not re.fullmatch(r"P-\d+", pid):
            continue
        entry = git("show", f"{head}:{PITFALLS}/{pid}.md")
        if entry is None:
            warnings.append(f"{PITFALLS}/INDEX.md lists {pid} but {PITFALLS}/{pid}.md does not exist")
            continue
        seen = sorted(re.findall(r"^-?\s*Seen:\s*(\d{4}-\d{2}-\d{2})", entry, re.M))
        last = seen[-1] if seen else ""
        count = sum(1 for i, day in exposures if i == pid and day > last)
        stored = row.get("state", "").lower()
        current = "dormant" if stored == "active" and count >= DORMANT_AFTER else stored
        out[pid] = {"state": current, "seen": len(seen), "last_seen": last or None, "exposures": count}
        if stored == "active" and len(seen) >= 2:
            warnings.append(f"{pid} was seen {len(seen)} times but its state is active -> mark it due when folding")
    return out, warnings


def single_account(config):
    """(problems, warnings) for a config whose bot is its owner: one account doing both jobs.

    The owner accepts that risk once, in the setup pull request they merge (`single_account: accepted`),
    and every run says it again. Grew from: the owner's decision that one account must not lock anyone
    out of auto mode, as long as the risk is stated and accepted on the record."""
    bot, owner, flag = config.get("bot"), config.get("owner"), config.get("single_account")
    if bot and owner and bot.lower() == owner.lower():
        if flag != "accepted":
            return [f"the bot is the owner ({owner}) and single_account is not 'accepted' -> run /dev-setup, "
                    "which explains the risk and records your choice"], []
        return [], [RISK_CLOUD if os.environ.get("CLAUDE_CODE_REMOTE") == "true" else RISK_LOCAL]
    if flag:
        return [], [f"single_account is set but the bot ({bot}) is not the owner -> remove it with /dev-setup"]
    return [], []


def apply_config(text, where, out):
    """Read the config into out: the bot, the fix-round limit, and what is wrong with it."""
    config = read_config(text)
    out["config"] = where
    out["bot"] = config.get("bot")
    if config.get("fix_rounds", "").isdigit():
        out["fix_rounds"]["limit"] = int(config["fix_rounds"])
    if config.get("mode") != "auto":
        out["problems"].append(f"mode is '{config.get('mode')}' in .kuei/config.yml on the {where}, not 'auto' (see the CHANGELOG)")
    else:
        found, said = single_account(config)
        out["problems"].extend(found)
        out["warnings"].extend(said)


INTERVAL = {"L1": 1, "L2": 3, "L3": 7, "L4": 21}  # days until a node is due again, by level


def research(head, today):
    """What research has due, read from the `research` branch, and the merged tasks nobody has studied.

    A node is due once its level's interval has passed since the date in its Evidence cell. A merged task
    (a folder under docs/tasks/ on the default branch) is studied once the research branch has a topic
    `task-<slug>`; the oldest unstudied come first, since the context fades fastest for them."""
    out = {"branch": False, "due": [], "not_studied": [], "not_studied_more": 0}
    branch = "origin/research"
    topics = set()
    if git("rev-parse", "--verify", "--quiet", branch) is not None:
        out["branch"] = True
        for path in (git("ls-tree", "-r", "--name-only", branch, "docs/learning") or "").splitlines():
            parts = path.split("/")
            if len(parts) >= 4:
                topics.add(parts[2])
            if len(parts) == 4 and parts[3] == "map.md":
                for row in table(git("show", f"{branch}:{path}") or ""):
                    level, day = row.get("level", ""), re.search(r"\d{4}-\d{2}-\d{2}", row.get("evidence", ""))
                    if level in INTERVAL and day:
                        due = (date.fromisoformat(day.group(0)) + timedelta(days=INTERVAL[level])).isoformat()
                        if due <= today:
                            out["due"].append({"topic": parts[2], "node": row.get("node", ""), "level": level, "due": due})
    merged = sorted({p.split("/")[2] for p in (git("ls-tree", "-d", "--name-only", head, "docs/tasks/") or "").splitlines()
                     if p.count("/") == 2})
    unstudied = []
    for slug in merged:
        if f"task-{slug}" not in topics:
            since = git("log", "--format=%cs", "--reverse", head, "--", f"docs/tasks/{slug}") or ""
            unstudied.append({"slug": slug, "since": since.splitlines()[0] if since else None})
    unstudied.sort(key=lambda u: (u["since"] or "", u["slug"]))
    out["not_studied"], out["not_studied_more"] = unstudied[:3], max(0, len(unstudied) - 3)
    return out


def state(argv):
    out = {"task": None, "approved": False, "brief_commit": None, "open_tasks": [], "tickets": {}, "pitfalls": {},
           "config": None, "research": {},
           "fix_rounds": {"limit": 2, "used": {}, "exhausted": []}, "next_task": None, "bot": None, "problems": [], "warnings": []}
    problems = out["problems"]
    # --prune: a task branch deleted on GitHub must not linger here as an open task.
    if git("fetch", "--prune", "--quiet", "origin") is None:
        problems.append("cannot fetch from origin -> check the network and the repository access")
        return out
    head = git("symbolic-ref", "--short", "refs/remotes/origin/HEAD") or "origin/main"

    # The config asks for auto mode. It is written at the first write (the first /kuei <request>) on
    # that task's branch, and reaches the default branch with the task's pull request; until then it is
    # read from the task branch. Grew from: a setup step every project had to run before anything.
    main_config = git("show", f"{head}:.kuei/config.yml")
    if main_config is not None:
        apply_config(main_config, "default branch", out)

    out["research"] = research(head, date.today().isoformat())
    out["pitfalls"], said = pitfalls(head)
    out["warnings"].extend(said)

    tasks = []
    road = git("show", f"{head}:{ROADMAP}")
    if road is not None:
        tasks, found = roadmap(road)
        problems.extend(found)
        out["next_task"] = next_task(tasks)

    # One task at a time: the next starts from the merged main.
    out["open_tasks"] = sorted(b.strip().removeprefix("origin/task/") for b in
                               (git("branch", "-r", "--no-merged", head, "--list", "origin/task/*") or "").splitlines() if b.strip())
    slug = argv[0] if argv else (out["open_tasks"][0] if len(out["open_tasks"]) == 1 else None)
    if slug is None:
        if len(out["open_tasks"]) > 1:
            problems.append(f"several open tasks ({', '.join(out['open_tasks'])}) -> one runs at a time: merge or delete all but one")
        return out
    out["task"] = slug
    others = [t for t in out["open_tasks"] if t != slug]
    if others:
        problems.append(f"task/{', task/'.join(others)} not merged -> merge it, or delete its branch if it was abandoned")
    branch = f"origin/task/{slug}"
    if git("rev-parse", "--verify", "--quiet", branch) is None:
        problems.append(f"no task/{slug} on the remote -> agree a brief first")
        return out
    if main_config is None:
        task_config = git("show", f"{branch}:.kuei/config.yml")
        if task_config is None:
            problems.append(f"no .kuei/config.yml on the default branch or task/{slug} -> /kuei <request> writes it when it agrees a brief")
        else:
            apply_config(task_config, f"task/{slug}", out)
    # A roadmap task starts only once what it depends on is done.
    entry = next((t for t in tasks if t["slug"] == slug), None)
    waiting = [d for d in (entry or {}).get("depends_on", []) if not any(t["slug"] == d and t["done"] for t in tasks)]
    if waiting:
        problems.append(f"'{slug}' depends on {', '.join(waiting)}, not done in {ROADMAP}")

    # The approval names the commit that last changed the brief. Grew from: a gate that
    # opened on a draft brief, and a brief changed after it was approved.
    brief = git("show", f"{branch}:docs/tasks/{slug}/brief.md")
    if brief is None:
        problems.append(f"no docs/tasks/{slug}/brief.md on task/{slug} -> agree it first")
        return out
    out["warnings"] += brief_warnings(brief)
    out["brief_commit"] = git("log", "-1", "--format=%h", branch, "--", f"docs/tasks/{slug}/brief.md")
    trail = git("show", f"{branch}:docs/tasks/{slug}/trail.tsv") or ""
    out["warnings"] += trail_warnings(trail)
    approvals = trail_cells(trail, "brief-approved", r"[0-9a-f]{7,40}")
    out["approved"] = bool(approvals) and approvals[-1][:7] == (out["brief_commit"] or "")[:7]

    # Tickets: the work/ branches on the remote, landed or not on the task branch. A ticket lands
    # by a --no-ff merge (references/sessions.md), so it has landed when its tip is a merged-in
    # parent of a merge commit on the task branch. Being an ancestor is not enough: a branch made
    # for a builder that has not committed yet points at the task branch's own history.
    merged = set()
    for line in (git("log", "--merges", "--format=%P", branch) or "").splitlines():
        merged.update(line.split()[1:])
    for ref in (git("branch", "-r", "--list", f"origin/work/{slug}/*") or "").splitlines():
        ref = ref.strip()
        landed = git("rev-parse", ref) in merged
        out["tickets"][ref.rsplit("/", 1)[-1]] = "landed" if landed else "open"

    # Fix rounds: one trail row `fix-round <T-nn or main>` per round, pushed when the round
    # starts, counted here so a loop that never passes stops at the limit instead of running on.
    # Exhausted means no round is left to start; the round the last row started still runs to its
    # verdict (references/verdicts.md, "The limit").
    rounds = out["fix_rounds"]
    for scope in trail_cells(trail, "fix-round", r"T-\d+|main"):
        rounds["used"][scope] = rounds["used"].get(scope, 0) + 1
    rounds["exhausted"] = sorted(s for s, n in rounds["used"].items() if n >= rounds["limit"])
    return out


def update_warnings():
    """A newer release than the one in .claude/skills/, or a user-level copy that hides it.
    Asks install.py beside the setup skill; an install it cannot find, or a source it cannot reach,
    says nothing, since being offline must not change what the gate decides."""
    script = Path(__file__).resolve().parent.parent / "dev-setup" / "install.py"
    if not script.is_file():
        return []
    try:
        done = subprocess.run([sys.executable, str(script), "--check", "--json"], capture_output=True,
                              text=True, timeout=30)
        report = json.loads(done.stdout)
    except (subprocess.SubprocessError, OSError, ValueError):
        return []
    if not report.get("installed"):
        return []
    found = []
    if report.get("update"):
        found.append(f"skills {report['installed']} installed, {report['latest']} released -> run /dev-setup again to upgrade")
    found += [f"{p} hides the repository's skills -> remove it" for p in report.get("shadowed_by", [])]
    return found


def main(argv):
    out = state(argv)
    out["warnings"] += update_warnings()
    print(json.dumps(out, indent=2))
    return 1 if out["problems"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

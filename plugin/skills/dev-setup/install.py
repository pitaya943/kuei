#!/usr/bin/env python3
"""Install the kuei skills into a repository's .claude/skills/, or check for a newer release.

Run from the root of the repository the skills are for:

    python3 install.py --check            # installed version, latest release, anything that hides them
    python3 install.py                    # install the latest release
    python3 install.py --version v0.7.0   # install one release
    python3 install.py --from <checkout>  # install from a toolkit checkout already on disk

Why the repository and not the session: a cloud session loads the skills a repository commits under
.claude/skills/, and every session started on the repository gets them, the independent verifier's
included. The install is a change to commit on a branch and merge through a pull request, so the
version a project runs is in its history and an upgrade is reviewed like any other change.

What it replaces: the folders `kuei`, `how`, `why` and `spec`, every `dev-*`, `rs-*` and `kuei-*`
folder, and those of the harness's earlier name (`shilaycow`, `sc-*`, `shilaycow-*`) under the
destination. Other skills are left alone. It copies into a new folder first and swaps only once the
copy is complete, so a failed download leaves the previous install as it was.

Skills under ~/.claude/skills/ with the same names win over the repository's copy and hide it, so
--check and an install both warn about them, but only once the repository has a copy: before that,
they are the install itself (the setup script's), and nothing is hidden.

Standard library only; Python 3.9.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SOURCE = os.environ.get("KUEI_SOURCE", "https://github.com/pitaya943/kuei.git")
VERSION_FILE = Path("kuei") / "VERSION"
TAG = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")


# The harness's skill folders, by name. A fixed list rather than the release's own folders: an
# earlier version's folder that a later one dropped must still be removed. The price is that a skill
# of your own named how, why or spec is taken for ours.
OUR_NAMES = ("kuei", "how", "why", "spec", "shilaycow")
OUR_PREFIXES = ("dev-", "rs-", "kuei-", "sc-", "shilaycow-")


def ours(name):
    """Whether a skill folder name belongs to this harness, in this version or an earlier one."""
    return name in OUR_NAMES or name.startswith(OUR_PREFIXES)


def latest_tag(timeout=20):
    """The highest vX.Y.Z tag at the source, or None when it cannot be reached."""
    try:
        out = subprocess.run(["git", "ls-remote", "--tags", "--refs", SOURCE], capture_output=True,
                             text=True, timeout=timeout, check=True).stdout
    except (subprocess.SubprocessError, OSError):
        return None
    tags = [line.rsplit("/", 1)[-1] for line in out.splitlines()]
    tags = [t for t in tags if TAG.match(t)]
    return max(tags, key=lambda t: tuple(int(n) for n in TAG.match(t).groups()), default=None)


def installed(dest):
    path = dest / VERSION_FILE
    return path.read_text(encoding="utf-8").strip() if path.is_file() else None


def shadows():
    """Skill folders of ours under the user's own skills, which hide the repository's copy."""
    home = Path(os.environ.get("HOME", "/root")) / ".claude" / "skills"
    return sorted(str(p) for p in home.glob("*") if p.is_dir() and ours(p.name)) if home.is_dir() else []


def check(dest):
    latest = latest_tag()
    have = installed(dest)
    report = {"installed": have, "latest": latest,
              "update": bool(have and latest and TAG.match(have) and
                             tuple(map(int, TAG.match(have).groups())) < tuple(map(int, TAG.match(latest).groups()))),
              # Without a copy in the repository, the user-level skills are the install (the setup
              # script's), not something hiding one: telling the user to remove them would leave none.
              "shadowed_by": shadows() if have else []}
    return report


def fetch(version, into):
    """Clone the source at one tag into a folder; returns the checkout or exits."""
    done = subprocess.run(["git", "-c", "advice.detachedHead=false", "clone", "-q", "--depth", "1",
                           "--branch", version, SOURCE, str(into)], capture_output=True, text=True)
    if done.returncode != 0:
        sys.exit(f"cannot fetch {version} from {SOURCE}: {done.stderr.strip()}")
    return into


def newer_entries(changelog, since):
    """The CHANGELOG sections for releases after `since`, in the file's order (newest first)."""
    if not changelog.is_file() or not (since and TAG.match(since)):
        return ""
    floor = tuple(int(n) for n in TAG.match(since).groups())
    keep, out = False, []
    for line in changelog.read_text(encoding="utf-8").splitlines():
        heading = re.match(r"^## (\d+)\.(\d+)\.(\d+)", line)
        if heading:
            keep = tuple(int(n) for n in heading.groups()) > floor
        elif line.startswith("## "):
            keep = False
        if keep:
            out.append(line)
    return "\n".join(out).strip()


def install(source, dest):
    """Copy source/plugin/skills into dest, replacing only our folders; returns the version."""
    skills = source / "plugin" / "skills"
    version = "v" + json.loads((source / "plugin" / ".claude-plugin" / "plugin.json").read_text())["version"]
    if not (skills / "kuei").is_dir():
        sys.exit(f"{skills} has no kuei skill: not a toolkit checkout")
    dest.mkdir(parents=True, exist_ok=True)
    # An upgrade can need more than new skills (a workflow, a config key): the CHANGELOG says what.
    entries = newer_entries(source / "CHANGELOG.md", installed(dest))
    if entries:
        print(f"Upgrade steps since {installed(dest)}, from CHANGELOG.md:\n\n{entries}\n")
    # Stage next to the destination, so the swap below is a rename on the same file system.
    stage = Path(tempfile.mkdtemp(prefix=".kuei-new-", dir=dest))
    try:
        for folder in sorted(p for p in skills.iterdir() if p.is_dir()):
            shutil.copytree(folder, stage / folder.name)
        (stage / VERSION_FILE).write_text(version + "\n", encoding="utf-8")
        for old in sorted(p for p in dest.iterdir() if p.is_dir() and ours(p.name)):
            shutil.rmtree(old)
        for new in sorted(stage.iterdir()):
            new.rename(dest / new.name)
    finally:
        shutil.rmtree(stage, ignore_errors=True)
    return version


def main(argv):
    parser = argparse.ArgumentParser(description="Install or check the kuei skills in this repository.")
    parser.add_argument("--check", action="store_true", help="report versions and change nothing")
    parser.add_argument("--json", action="store_true", help="with --check, print JSON")
    parser.add_argument("--version", help="the release to install, such as v0.7.0 (default: the latest)")
    parser.add_argument("--from", dest="source", help="a toolkit checkout to install from instead of fetching")
    parser.add_argument("--dest", default=".claude/skills", help="where to install (default: .claude/skills)")
    args = parser.parse_args(argv)
    dest = Path(args.dest)

    if args.check:
        report = check(dest)
        if args.json:
            print(json.dumps(report))
        else:
            print(f"installed: {report['installed'] or 'none'}  latest: {report['latest'] or 'unknown (source not reachable)'}")
            if report["update"]:
                print(f"update available: python3 {Path(__file__).name} --version {report['latest']}, then read "
                      f"CHANGELOG.md for the steps between {report['installed']} and {report['latest']}")
        for path in report["shadowed_by"]:
            print(f"warning: {path} hides this repository's copy; remove it (and the setup script that installs it)",
                  file=sys.stderr)
        return 0

    # Installing into a folder that is not inside a repository would put the skills where no
    # session looks for them, and nothing would show the change for review.
    if args.dest == ".claude/skills" and not Path(".git").exists():
        sys.exit("run this from the root of the repository the skills are for")
    if args.source:
        version = install(Path(args.source), dest)
    else:
        tag = args.version or latest_tag()
        if tag is None:
            sys.exit(f"cannot reach {SOURCE} to find the latest release; pass --version or --from")
        with tempfile.TemporaryDirectory() as tmp:
            version = install(fetch(tag, Path(tmp) / "src"), dest)
    print(f"installed kuei {version} into {dest}. Commit it on a branch and merge it through a pull request;"
          f" sessions started after that have the skills.")
    for path in shadows():
        print(f"warning: {path} hides this repository's copy; remove it (and the setup script that installs it)",
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

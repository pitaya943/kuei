---
name: dev-setup
description: "Use when you want the boundary on GitHub (a ruleset, a bot account, labels, deny rules, optional checks), or again to check the real settings still match. Optional: /kuei works without it. Don't use to start a task: use /kuei."
---

# Setup

Put the one boundary in place: `main` changes only through a pull request the owner approves, and the agent's account cannot approve its own. Then record the settings every other skill reads.

None of this is required. The first `/kuei <request>` writes the config and the `CLAUDE.md` section when they are missing, and every other skill works without them. What this adds is the boundary on GitHub's side, which nothing else puts in place: the ruleset that keeps agents out of `main`, the bot's role, the labels a run files issues under, the deny rules, and the optional checks.

## Inputs

A GitHub repository and its owner in the conversation. Ask as little as you can find out yourself: the owner is the repository's owner in its remote URL, and the bot is who your GitHub tools say you are when you act as the bot (never the owner, unless the owner has accepted one account); ask the owner only to confirm both. Do not ask for a test command: take it from what the repository already runs (`package.json`, `pyproject.toml`, `Makefile`, a CI workflow), or leave it empty in a new project. The first task that adds a test suite sets it, in its own pull request.

First find out who you are on GitHub, because that decides who does what:

- **You act as the bot** (the usual case in a cloud session). You cannot change repository settings, and that is the point of the boundary. The owner does the privileged steps by hand on github.com; you do everything else and check the result.
- **You act as the owner with admin rights** (a local session with the owner's `gh`, or a cloud session connected to the owner's account). Ask whether the owner has a bot account. With one, you can do all of it yourself where your tools allow, and the work's sessions are then connected to the bot. Without one, the owner may still use auto mode with one account: explain what that costs from `single-account.md` beside this file, and go on only if they accept it.

## Done when

All of these hold, and you have shown the owner what you checked:

1. The bot account is a collaborator with the Write role, not Admin. With one account (`single-account.md`), this item does not apply.
2. A ruleset on the default branch requires a pull request with one approval, dismisses stale approvals on push, and blocks force pushes and deletion. The only bypass is the repository admin role, for pull requests only: the owner can merge their own pull request without a second approver, and nobody can push to the branch directly. `ruleset.json` beside this file is that ruleset.
3. The repository setting **Automatically delete head branches** is on, so a branch goes once its pull request is merged. Where your GitHub tools do not show the setting, the owner confirms it.
4. `.kuei/config.yml` exists (written by the first task when it ran before this; then check it rather than write it) with `owner`, `bot`, `mode: auto`, `test_command` (empty while the project has no tests), `fix_rounds: 2` (at most two fix rounds for each ticket judged on its own and for the pull request into `main`; do not ask, tell the owner they may change it), and `check_skills: true` where the owner chose the skill check; with one account, `bot` is the owner's login and the line `single_account: accepted` is there too, written only after the owner has said yes to `single-account.md` in this conversation: having no second account is not a yes.
5. `CLAUDE.md`, which sessions read when they start, has the section in `claude-section.md` beside this file, copied as it is: the owner's standing permission to push branches, and where each piece of state lives. It names places, never one task's details, so it stays the same from task to task. An existing section is updated to match. Where the project keeps its rules in `AGENTS.md`, the section goes there and `CLAUDE.md` imports it with a line `@AGENTS.md`; `.gitignore` ignores `.kuei/worktrees/`, where research keeps its worktree, and `__pycache__/`, which running the gate or a test leaves behind. Add the setup files to the commit by path, never all at once: anything else in the working tree, a secret above all, would go in with them.
6. `.claude/settings.json` has the `permissions.deny` entries in `settings.json` beside this file, which stop Claude Code from running `gh pr merge` or the GitHub tools that merge or turn on auto-merge, in every permission mode and whoever the session acts as: the only lock for a session connected as the owner, whom the ruleset lets merge. Where `.claude/settings.json` exists, add the entries to its `permissions.deny` list and keep everything else.
7. Items 4 to 6, and the options the owner chose, are on a branch with a pull request open, not pushed to `main`; the labels `needs-owner` and `later` exist on the repository. In a cloud session do not try to create them, since its GitHub access cannot: the owner creates them (`by-hand.md` step 4) and you read them back; acting as the owner in a local session, create them with `gh api`.
8. Every cloud session started on the repository, the verifier's included, has the skills; a repository's own plugin settings are not loaded in cloud sessions. Run `python3 <this skill's folder>/install.py --check` from the repository root and go by what it reports. `installed` is a version: the skills are committed in `.claude/skills/`; where it is older than `latest`, run `install.py` without `--check` and add `.claude/skills/` to the setup pull request, and where it warns that a folder under `~/.claude/skills/` hides the repository's copy, the owner removes the cloud environment's setup script before starting another session, since a user-level skill wins over the repository's. `installed` is `null` and this skill's folder is under `~/.claude/skills/`: the skills come from a setup script (`install-skills.sh` beside this file); that holds as it is, so do not install into the repository unasked. Tell the owner the script must name the latest release, and ask whether to move to the repository instead. `installed` is `null` otherwise: a plugin on the owner's own computer, which cloud sessions do not have; ask which of the two the owner wants for cloud sessions.

## Options the owner chooses

Offer both, with what each stops and what it costs, and write only what the owner picks; no answer is a no. Recommend the verdict check to an owner who will let runs work unattended: then nobody watches each push, and it is the only thing on GitHub that tells a judged head from one pushed after its verdict. Recommend the skill check with it where the skills are committed in the repository. Run again, this skill offers them again.

- **The verdict check.** `.github/workflows/kuei-verdict.yml`, a copy of `workflows/kuei-verdict.yml` beside this file, posts the status `kuei/verdict` on the head of each pull request into the default branch, whoever opened it, each time a comment is posted there (the builder's `Ready.` and the verdict are comments): green only when the newest verdict naming that exact commit is a PASS signed with a `Session:` that signed no `Ready.` comment and no commit's `Claude-Session:` trailer, and every commit is linked to the bot or the owner. Once it is on the default branch, the owner makes the ruleset require it (`by-hand.md` step 2), and GitHub refuses to merge a head nobody judged, or one pushed after its verdict. It costs a verdict on every pull request into the default branch, the owner's own included (they merge those by bypassing the rule as admin), and needs GitHub Actions. It runs on comments, not on `pull_request_target`, which GitHub refuses on public repositories by default; a new head has no status until the next comment, and a required check with no status does not pass. Without it, whether a head was judged rests on the run's own rules and on the owner reading the verdict before merging.
- **The skill check**, only with the verdict check and only where the skills are committed under `.claude/skills/`: the line `check_skills: true` in the config. A verifier loads its skills from the branch it judges, so a pull request could change `dev-verify` and be judged by the changed copy; with this on, a pull request that touches the harness's skill folders is red unless every file there matches the release in `.claude/skills/kuei/VERSION`, byte for byte. It costs editing those skills in place: an upgrade must come from `install.py`, and a skill of your own named like the harness's (`how`, `why`, `spec`, `dev-*`, `rs-*`, `kuei-*`) is compared too.

## How

**As the bot.** Walk the owner through items 1 to 3 and the labels one step at a time, from `by-hand.md` beside this file, and wait for them to say each is done. Meanwhile write items 4 to 6 and open the pull request. Then check, and say for each item whether you confirmed it or the owner must look:

- who you are, and that you can push a branch but hold no admin role;
- the rules in force on the default branch. They can be read without admin rights (`GET /repos/<owner>/<repo>/rules/branches/<branch>`); compare them with `ruleset.json`. If you cannot reach that from here, say so and ask the owner to read the ruleset page to you.

Never test the boundary by trying to push to `main`: if the boundary is missing, the test is the damage it was meant to prevent.

**As the owner.** Do items 1 to 3 with `gh api`, sending `ruleset.json` as the body, then items 4 to 7, the labels included. A cloud session's GitHub proxy refuses settings and ruleset writes, so there the owner does items 2 and 3 by hand from `by-hand.md`, as with the bot. The owner still does what only a person can: accepting the invitation as the bot, and connecting GitHub on claude.ai to the bot account with the Claude GitHub App installed on this repository.

Either way: say why at each step. One file is the harness's own: `.github/workflows/kuei-verdict.yml`, where the owner chose the verdict check. When it differs from this version's copy, replace it in the setup pull request, so an upgrade reaches it. Where the config has `single_account: accepted` and a bot account now exists, the setup pull request sets `bot` to the bot's login and removes that line. Never overwrite any other file that exists: it is the owner's, and setup cannot tell what in it matters. Add a section or report the difference. Once the project has a workflow that runs its test command on pull requests, the ruleset also requires that check to pass (`required_status_checks`, `by-hand.md` step 2), so a red suite cannot be merged whatever a verdict says; until then, passing tests rest on the verifier's run, and the setup check says so. Propose that workflow; the owner adds it, since it lives under `.github/`.

To upgrade, which is running this skill again: when `install.py --check` reports a newer release, `install.py` prints the `CHANGELOG.md` entries after the installed version: do each upgrade step they list, all in the one setup pull request with the new skills. The new skills load in sessions started after it is merged.

To check an existing setup, compare each item with what GitHub reports and list actual against expected. Change nothing.

When every item holds, the owner merges the setup pull request; the items are what must hold before that merge. Once they say it is merged, fetch and check that the config is on the default branch. If they chose the verdict check, one step remains that only a merged workflow allows: walk them through the end of `by-hand.md` step 2 (require `kuei/verdict` in the ruleset), then read the rules in force and confirm it is there. Then end with the next step in plain words: setup is done, and the first task starts by typing `/kuei` (`/kuei:kuei` for a plugin install) with what they want built, in this session or a new one in the same environment. Do not start a session for them: agreeing a brief needs them present, and a session nobody opens is left behind.

## Stop when

- The repository shows signs of production use (deploy configuration, real secrets, `.env` files). Say that this is outside what the harness guards and let the owner decide.
- Rulesets are unavailable on this repository's plan. Report it; do not substitute something weaker silently.
- You act as the owner in a cloud session, and the owner has a bot account. Stop: the sessions that will do the work must act as the bot, and switching the connection mid-session breaks a session's GitHub access. Have the owner connect the bot first.
- You act as the owner, there is no bot, and the owner has not accepted `single-account.md`. Write no config: without it every skill still works in manual mode.

## Outputs

A setup pull request and what you checked; when you act as the owner, also the ruleset and the collaborator invitation.

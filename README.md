# kuei

Skills for Claude Code that take a task from a vague idea to a pull request you can trust, while a server-side boundary keeps the agent out of `main`. Built for Claude Code only, locally or in its cloud sessions; other hosts are not supported.

<p align="center">
  <img src="assets/task-flow.webp" alt="How a task flows through kuei. With you: /kuei says back what you asked and writes a brief of scenarios, a fresh reader says the brief back beside your own words and you approve, then you type /kuei run and state.py checks that one task is open and its brief is approved before handing over. Once the gate holds, unattended, the agent acting as a bot: planning tickets with a risk level each, building, finishing (the spec and the pull request's description), judging, and fixing on FAIL until a new head gets a new verdict. PASS, then your call on GitHub: ready for you with a merge card and how to try it, you merge, merged; or you send it back. Underneath: the bot has Write only; with /dev-setup a ruleset protects main, so only you can merge.">
</p>

- **Skills you can use on their own**, one for each practice in the development cycle.
- **Auto mode** composes them behind one command: `/kuei` agrees the task with you, then `/kuei run` checks that everything is ready and works unattended through fresh builder and verifier sessions. `/kuei` alone says where things stand.
- **A boundary on GitHub's servers**: the agent works as a bot with the Write role only, and a ruleset protects `main`, so only you can merge. If you turn on the verdict check at setup, GitHub also refuses a head without a PASS from a session that signed none of the work: a required status passes only on a commit with a PASS, so a commit nobody judged cannot be merged. As admin you can still bypass it, on purpose. Claude Code's deny rules in your repository are the second lock: they stop `gh pr merge` and the GitHub merge tools even in a session connected as you.

Quality comes from checking results (an independent verifier, reading the code, breaking each behaviour to see its test fail), not from prescribing steps. How it all fits together, with diagrams: **[ARCHITECTURE.md](ARCHITECTURE.md)**. What each agent reads, role by role: **[VISIBILITY.md](VISIBILITY.md)**.

## Requirements

**Manual mode** (you call each skill yourself) needs only Claude Code and `git`, plus Python 3.9 or later to run the installer if you install the skills into your repository. None of auto mode's requirements below apply to it: no bot, no ruleset, no `/dev-setup`.

**Auto mode** (`/kuei`, then `/kuei run` working unattended) is safest with all of the following. The first `/kuei <request>` writes the config and asks whether the agent acts as a second account or as you; `/dev-setup`, which is optional, puts the rest in place and checks it again whenever you run it. Before every run, `/kuei run` checks what can change between runs (auto mode is on, one task, the brief you approved) and confirms it acts as the bot.

| Requirement | Why |
|---|---|
| A GitHub repository where rulesets are available: public, or private on a plan that offers them | the ruleset is what keeps the agent out of `main` |
| A second GitHub account for the agent (the bot), invited to the repository with the **Write** role, never Maintain or Admin. Recommended, not required: see *One account or two* below | the agent can push branches and open pull requests, but cannot change the ruleset or merge |
| The ruleset from `dev-setup` active on the default branch | `main` changes only through a pull request you merge |
| Optional: the verdict check, which needs GitHub Actions, and once the setup pull request is merged, the status `kuei/verdict` required in the ruleset with GitHub Actions as its source | you can merge only a head that has a PASS |
| The repository setting **Automatically delete head branches** turned on | a task's and its tickets' branches go once merged; tracking issues close when you merge the task, through `Closes #<n>` |
| Sessions that act as the bot: in a cloud environment, GitHub connected on claude.ai as the bot account, with the Claude GitHub App installed on the repository; on your own computer, `git` and `gh` logged in as the bot. With one account, the bot is you | acting as you puts the agent past the ruleset's merge rule |
| Permission for sessions to push `task/`, `work/`, `spike/` and `chore/` branches. The first `/kuei <request>` (or `/dev-setup`) writes it into your repository's `CLAUDE.md`, which every session reads when it starts, together with a short map of where each piece of state lives; a cloud session otherwise pushes only its own `claude/…` branch. If a session still asks, say so in your first message | the task's work lives on those branches |
| Network access to `github.com` (installing the skills, `git`) | |
| Python 3.9 or later in the session | the gate, `state.py`, is a Python script |
| Sessions able to start other sessions, for the independent verifier, and the skills in every one of them: committed in the repository (install option 2), or installed by a setup script from a source any session can reach (option 3). A verifier session carries only the repository it judges; without the skills it stops and says so. Where the agent cannot start a session, it stops and says so: a verifier must never share a session with the work | the verifier must share nothing with whoever built the work |

### One account or two

With only your own account, the agent acts as you. The first `/kuei <request>` (or `/dev-setup`) explains what that costs and, only on your explicit yes, records `single_account: accepted` in `.kuei/config.yml`; merging the pull request that adds it is your acceptance, and every `/kuei run` repeats the warning. What still stops the agent:

| The agent could… | Two accounts | One account, cloud session | One account, local session |
|---|---|---|---|
| Change settings or rulesets, delete the repository | stopped: the bot has Write only | stopped by the cloud session's GitHub proxy | **not stopped**: it holds your admin rights |
| Push or force-push to `main`, delete `main` | stopped by the ruleset | stopped by the ruleset | stopped by the ruleset, which it can remove first |
| Merge a pull request into `main` | stopped: it needs you | **not stopped**: your bypass applies to it too | **not stopped** |

Either way the agent is told never to merge, and the deny rules refuse the usual merge commands; with one account nothing else does. A merge can be reverted. The ruleset needs a public repository, or a plan that offers rulesets on private ones.

Not meant for projects with production environments, real users or real data (see Limits).

## Install

**1. Claude Code (terminal)**

```bash
claude plugin marketplace add pitaya943/kuei
```

```bash
claude plugin install kuei@kuei
```

Plugin skills are namespaced, so you call them as `/kuei:kuei`, `/kuei:how`, and so on. In an open session, the same thing is `/plugin marketplace add pitaya943/kuei`, then `/plugin install kuei@kuei`.

**2. In your repository (cloud sessions)**

Cloud sessions load the skills a repository commits under `.claude/skills/`. From the root of your repository, in a cloud session or on your own computer:

```bash
git -c advice.detachedHead=false clone -q --depth 1 --branch v0.1.2 https://github.com/pitaya943/kuei.git /tmp/kuei-src && python3 /tmp/kuei-src/plugin/skills/dev-setup/install.py --from /tmp/kuei-src
```

Commit `.claude/skills/` on a branch and merge it through a pull request; before `/dev-setup` has run there is no verdict to require, and once it has, merge this one as admin, as you do your own. Sessions started on the repository after that have `/kuei`, `/dev-setup` and the rest, the session that judges your pull requests included; the session that ran the install does not, since a session finds a new skill folder only if `.claude/skills/` existed when it started.

To check for a newer release later, run `python3 .claude/skills/dev-setup/install.py --check`; `/dev-setup` does it too, and the gate of `/kuei run` warns when you are behind. To upgrade, run `/dev-setup` again: it runs `install.py`, which installs the latest release and prints the CHANGELOG entries since yours, and puts the new skills and any upgrade step in one pull request.

**3. Claude Code cloud environment (setup script)**

If you would rather keep the skills out of the repository, paste this into the **Setup script** of every environment you start the repository's sessions in. Its network must reach `github.com`.

```bash
rm -rf /tmp/kuei-src
git -c advice.detachedHead=false clone -q --depth 1 --branch v0.1.2 https://github.com/pitaya943/kuei.git /tmp/kuei-src \
  && mkdir -p "${HOME:-/root}/.claude/skills" \
  && rm -rf "${HOME:-/root}"/.claude/skills/{kuei,how,why,spec,shilaycow} "${HOME:-/root}"/.claude/skills/{dev,rs,kuei,sc,shilaycow}-* \
  && cp -r /tmp/kuei-src/plugin/skills/. "${HOME:-/root}/.claude/skills/" \
  || echo "kuei skills were not installed" >&2
```

Use one of options 2 and 3, not both: skills under `~/.claude/skills/` win over the repository's and hide them, so an old setup script would keep you on its version. The script installs the version its `--branch` tag names and removes the skills an earlier version left; to move to a later version, change the tag. It does not stop the session from starting if the clone fails, so a session without the skills still opens and says the command is unknown.

Where this README names a command, a plugin install puts `kuei:` in front of it (`/kuei:dev-verify`, `/kuei:how`). A plugin installed on your own computer is not available in cloud sessions.

## Get started

1. **Optionally, once per repository**: run `/dev-setup` to put the boundary on GitHub (invite a bot account as a Write collaborator, import the ruleset that protects `main`, turn on automatic deletion of merged branches, create the `needs-owner` and `later` labels, write the deny rules in `.claude/settings.json`, and offer two checks you may turn on: the verdict check, recommended if runs will work unattended, and with it the skill check, see *Limits*). Without it, nothing on GitHub keeps an agent out of `main`; every skill still works.
2. **For every task**, start with `/kuei` and describe what you want. The first time, it asks one question (one GitHub account or two) and writes the config. Discuss as long as you like; it writes the brief on the task's branch.
3. **When you approve the brief**, type `/kuei run`. It runs a gate first (auto mode is on, the brief is the version you approved, no other task is open; anything off in the brief's shape is a warning, not a stop), and the agent confirms with its own GitHub tools that it acts as the bot. Nothing starts unless every check holds; if one fails, it tells you what to fix. Nothing else starts the unattended part, whatever else you type.

Skipping step 1 is fine: every skill works on its own in your session, and nothing is merged for you.

## Usage

```text
/kuei add CSV export to the reports page
/kuei run
/kuei
/kuei help
/kuei I want to understand how billing retries work
/how how does a session token get refreshed?
/why why do we retry payments three times?
/dev-prove the discount must never go below zero
/dev-verify pull request #42
/dev-blast-radius I changed the date parser that billing and reports share
/dev-setup
```

## Which skill should I use?

**Most of the time: `/kuei`, then `/kuei run`.** Use them for anything that changes how your product behaves. `/kuei` sharpens the request into scenarios with you; `/kuei run` then plans, builds, verifies and reports on its own, calling the other skills as it needs them. Run `/kuei run` again to resume a run, or `/kuei` again to go on talking about the brief.

The rest are for when you want one practice on its own. Type `/kuei help` for the same list in your session; it runs nothing, so it works offline and in either mode.

| You want to… | Use |
|---|---|
| **Understand** how part of the system works now | `/how` |
| **Understand** why something is the way it is | `/why` |
| **Understand** what the whole system does, or check an area against the code | `/spec` |
| **Change** something as a whole task that ends in a pull request | `/kuei`, then `/kuei run` |
| **Change** something one step at a time: design and cut tickets, prove a behaviour, weigh two designs, drive the app | `/dev-plan`, `/dev-prove`, `/dev-principles`, `/dev-try-it` |
| **Check nothing broke**: an independent PASS or FAIL on a pull request | `/dev-verify` |
| **Check nothing broke** elsewhere after a change to shared code | `/dev-blast-radius` |
| **Learn** a topic or a task dev did, find and read its sources, explain it back, practise | `/rs-tell-me-about`, `/rs-question`, `/rs-grill`, `/rs-landscape`, `/rs-sources`, `/rs-read`, `/rs-explain-back`, `/rs-wait-what`, `/rs-review` |
| **Learn from a session** that needed correcting: what wording, rule or check should change | `/kuei-reflect` |
| **Stop a mistake repeating**: make it an eval case, find its class, propose the guard | `/kuei-correct` |
| **Set up** auto mode, upgrade the skills, or check that the setup still holds | `/dev-setup` |
| Know where a task stands, or which skill fits a job | `/kuei` |

## Skills

| For | Skill | Use it when |
|---|---|---|
| Understand | [how](plugin/skills/how/SKILL.md) | you need to know how part of the system works now |
| Understand | [why](plugin/skills/why/SKILL.md) | you need to know why something is the way it is, from the record |
| Understand | [spec](plugin/skills/spec/SKILL.md) | `docs/spec/` should describe what the whole system does now |
| Change | [kuei](plugin/skills/kuei/SKILL.md) | you hand over a whole task: agree its brief, then `run` it unattended to a pull request, with a decision log, a description you can check, and a Retro that keeps its mistakes from repeating; or you want to know where things stand |
| Change | [dev-task](plugin/skills/dev-task/SKILL.md) | another name for `/kuei`, for handing over a task |
| Change | [dev-plan](plugin/skills/dev-plan/SKILL.md) | a brief is approved: design the shape when the scenarios leave it open, then cut the work into tickets |
| Change | [dev-prove](plugin/skills/dev-prove/SKILL.md) | you change behaviour and must prove it, never with a test that cannot fail |
| Change | [dev-principles](plugin/skills/dev-principles/SKILL.md) | writing or reviewing code: the judgements a good engineer applies |
| Change | [dev-try-it](plugin/skills/dev-try-it/SKILL.md) | your project needs its own skill for starting and driving the app |
| Check | [dev-verify](plugin/skills/dev-verify/SKILL.md) | a pull request needs a PASS or FAIL from a session that built none of it |
| Check | [dev-blast-radius](plugin/skills/dev-blast-radius/SKILL.md) | a change to shared code could break something elsewhere |
| Learn | [rs-tell-me-about](plugin/skills/rs-tell-me-about/SKILL.md) | you want to learn a topic, or study a task dev did, starting from why you want it |
| Learn | [rs-question](plugin/skills/rs-question/SKILL.md) | curiosity, turned into one falsifiable research question |
| Learn | [rs-grill](plugin/skills/rs-grill/SKILL.md) | a critic attacks the assumptions behind a question, claim or explanation |
| Learn | [rs-landscape](plugin/skills/rs-landscape/SKILL.md) | a question: has research already answered it? |
| Learn | [rs-sources](plugin/skills/rs-sources/SKILL.md) | a topic needs its primary sources found and checked to exist |
| Learn | [rs-read](plugin/skills/rs-read/SKILL.md) | you read one source with the agent, in three passes |
| Learn | [rs-explain-back](plugin/skills/rs-explain-back/SKILL.md) | you explain a concept and want it checked against the sources |
| Learn | [rs-wait-what](plugin/skills/rs-wait-what/SKILL.md) | the last explanation did not land |
| Learn | [rs-review](plugin/skills/rs-review/SKILL.md) | spaced practice, and the questions dev left about its work |
| Improve | [kuei-reflect](plugin/skills/kuei-reflect/SKILL.md) | a session needed correcting: read its record in a new session and propose what to change, without changing anything |
| Improve | [kuei-correct](plugin/skills/kuei-correct/SKILL.md) | a mistake keeps coming back: turn it into an eval case, sort cases into classes by what fixes them, and propose the correction or guard |
| Set up | [dev-setup](plugin/skills/dev-setup/SKILL.md) | a repository needs the bot, the ruleset and the config, the skills need upgrading, or you want a check that the setup still holds |

## Limits

- Not meant for projects with production environments, real users or real data.
- With one account (`single_account: accepted`), GitHub does not stop the agent from merging into `main`, and in a local session it holds your admin rights.
- Without the verdict check, nothing on GitHub tells a judged head from an unjudged one: you read the verdict on the pull request before you merge.
- Every role acts as the same bot account. The verdict check confirms that the head has a PASS from the bot, not that an independent session wrote it; that rests on each verdict's `Session:` line and on the agent cooperating.
- The deny rules match commands by prefix and tools by name: `gh pr merge` inside a script, or a merge through `gh api`, is not refused, and a push you make yourself from a terminal is checked by the ruleset alone. They guard against mistakes; the ruleset and the required verdict are the lock.
- With the verdict check, as admin you can still bypass the required verdict when merging; GitHub makes you tick that on purpose.
- The verifier loads its skills from the branch it judges, so without the skill check a pull request could change the instructions it is judged by. With it (`check_skills: true`), a pull request that changes the harness's skills under `.claude/skills/` (`kuei`, `how`, `why`, `spec`, `dev-*`) is red unless they match a release byte for byte, so you cannot edit them in place; write a skill of your own beside them instead. An upgrade made with `install.py` passes.
- `install.py` and the setup script replace the `kuei`, `how`, `why` and `spec` skill folders and every `dev-*`, `rs-*` and `kuei-*` one they find, as well as those of the earlier name `shilaycow` (`shilaycow`, `sc-*`, `shilaycow-*`), so a skill you made yourself under those names would be removed.

## Credits

The text is our own; these ideas are not.

- [pstack](https://github.com/cursor/plugins/tree/main/pstack) (MIT) and [Matt Pocock's skills](https://github.com/mattpocock/skills) (MIT): the names and the questions behind `correct`, `blast-radius`, `how`, `why` and `sharpen`, and the ladder of evidence in `blast-radius`.
- [The Elephant-Goldfish Model](https://github.com/google/elephant-goldfish-model) (Apache-2.0): reviews by a reader who knows least. The brief reader before you approve, the verifier saying the work back before it judges, and the spec checked against the code all come from it.
- Anthropic's engineering writing: [Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills), for loading a skill's detail only when a step needs it; [effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents), for a run that rebuilds its state from the repository and a progress record; [effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents); and [demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), for the scenarios the skills are tested against.
- OpenAI's [harness engineering](https://openai.com/index/harness-engineering/): a short map in the file every session reads, not an encyclopedia, and rules enforced by the environment rather than written down.
- Manus's [context engineering lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus): restating the goal in a record the run rereads, which the goal list does.
- Cognition's [Don't build multi-agents](https://cognition.ai/blog/dont-build-multi-agents): one agent decides, and others are handed whole, independent pieces of work.

## License

MIT, see [LICENSE](LICENSE).

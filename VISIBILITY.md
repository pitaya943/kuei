# What each agent sees

kuei loads its instructions progressively: an agent starts with very little and reads a file only when a step needs it. This page shows, for every role, what is in its context when it starts and what it may read later, so you can see where each agent's view ends. It is generated from the skills' own text, so it changes whenever they do.

| Level | What it is | Drawn as |
|---|---|---|
| Always visible | the `kuei` section of `CLAUDE.md` and the descriptions of the 10 skills the model may load on its own: about 1031 tokens, the same for every role | the yellow box |
| Read in full | the role's entry files, in the order it reads them, and every file they say to read | blue boxes, solid arrows |
| Read when needed | a file read only under the condition written in its box; what it then reads is not drawn | grey dashed boxes and arrows |
| Task content | what the work itself holds: the brief, tickets, a script's output | green boxes |

Paths are relative to the skills folder (`.claude/skills/`, or the plugin's `skills/`); `docs/`, `.kuei/` and `Task: <slug>` (the tracking issue) are your repository's. Token counts are estimates (characters ÷ 3.6), for comparing roles, not for billing. Claude Code's own system prompt and tool descriptions are not counted.

| Role | Starts with (tokens) | Files read in full | Files read when needed | Task content |
|---|---|---|---|---|
| [orchestrator: status](#orchestrator-status) | 4116 | 2 | 9 | 2 |
| [orchestrator: agree](#orchestrator-agree) | 7014 | 3 | 17 | 8 |
| [orchestrator: run](#orchestrator-run) | 4581 | 2 | 13 | 2 |
| [orchestrator: finish](#orchestrator-finish) | 6398 | 4 | 13 | 5 |
| [builder](#builder) | 4690 | 5 | 2 | 6 |
| [verifier](#verifier) | 7315 | 7 | 2 | 5 |
| [reader](#reader) | 1930 | 2 | 0 | 2 |
| [steward](#steward) | 3874 | 3 | 0 | 2 |

## orchestrator: status

`/kuei` with nothing after it, or a question about progress: says where things stand, changes nothing.

<p align="center"><img src="assets/diagrams/visibility-orchestrator-status.png" alt="What the orchestrator, status role reads: kuei/SKILL.md, kuei/procedures/status.md in full, and when needed kuei/references/skills.md, kuei/procedures/agree.md, rs-tell-me-about/SKILL.md, kuei/procedures/run.md, kuei/every-agent.md, kuei/roles/builder.md, kuei/roles/verifier.md, kuei/roles/reader.md, kuei/roles/steward.md."></p>

| File | Read | Tokens |
|---|---|---|
| `kuei/SKILL.md` | in full, as an entry file | 1874 |
| `kuei/procedures/status.md` | in full, as an entry file | 1211 |
| `kuei/references/skills.md` | only: you type help; from `kuei/SKILL.md` | 1097 |
| `kuei/procedures/agree.md` | only: you make a request or talk about the brief; from `kuei/SKILL.md` | 2330 |
| `rs-tell-me-about/SKILL.md` | only: you give a topic, a question or #<n>; from `kuei/SKILL.md` | 1008 |
| `kuei/procedures/run.md` | only: you type run, the state is clean and the brief approved; from `kuei/SKILL.md` | 1676 |
| `kuei/every-agent.md` | only: dispatching an agent, or judging whether a verdict is independent; from `kuei/SKILL.md` | 483 |
| `kuei/roles/builder.md` | only: dispatching a builder: its You are given; from `kuei/SKILL.md` | 1027 |
| `kuei/roles/verifier.md` | only: dispatching a verifier: its You are given; from `kuei/SKILL.md` | 697 |
| `kuei/roles/reader.md` | only: dispatching the reader: its You are given; from `kuei/SKILL.md` | 416 |
| `kuei/roles/steward.md` | only: dispatching the steward: its You are given; from `kuei/SKILL.md` | 259 |
| `kuei/state.py` | task content: run, and its output read, from `kuei/SKILL.md` | — |
| `Task: <slug>` | task content: the tracking issue, from `kuei/procedures/status.md` | — |

## orchestrator: agree

`/kuei <request>`: agrees the brief with you, up to your approval.

<p align="center"><img src="assets/diagrams/visibility-orchestrator-agree.png" alt="What the orchestrator, agree role reads: kuei/SKILL.md, kuei/procedures/agree.md, kuei/references/brief.md in full, and when needed kuei/references/skills.md, kuei/procedures/status.md, rs-tell-me-about/SKILL.md, kuei/procedures/run.md, kuei/every-agent.md, kuei/roles/builder.md, kuei/roles/verifier.md, kuei/roles/reader.md, kuei/roles/steward.md, dev-setup/single-account.md, dev-setup/claude-section.md, kuei/references/trail.md, kuei/references/learning.md, spec/SKILL.md, dev-plan/SKILL.md, how/SKILL.md, why/SKILL.md."></p>

| File | Read | Tokens |
|---|---|---|
| `kuei/SKILL.md` | in full, as an entry file | 1874 |
| `kuei/procedures/agree.md` | in full, as an entry file | 2330 |
| `kuei/references/brief.md` | in full, from `kuei/procedures/agree.md` | 1779 |
| `kuei/references/skills.md` | only: you type help; from `kuei/SKILL.md` | 1097 |
| `kuei/procedures/status.md` | only: you type nothing, ask how things stand, or describe a job; from `kuei/SKILL.md` | 1211 |
| `rs-tell-me-about/SKILL.md` | only: you give a topic, a question or #<n>; from `kuei/SKILL.md` | 1008 |
| `kuei/procedures/run.md` | only: you type run, the state is clean and the brief approved; from `kuei/SKILL.md` | 1676 |
| `kuei/every-agent.md` | only: dispatching an agent, or judging whether a verdict is independent; from `kuei/SKILL.md` | 483 |
| `kuei/roles/builder.md` | only: dispatching a builder: its You are given; from `kuei/SKILL.md` | 1027 |
| `kuei/roles/verifier.md` | only: dispatching a verifier: its You are given; from `kuei/SKILL.md` | 697 |
| `kuei/roles/reader.md` | only: dispatching the reader: its You are given; from `kuei/SKILL.md` | 416 |
| `kuei/roles/steward.md` | only: dispatching the steward: its You are given; from `kuei/SKILL.md` | 259 |
| `dev-setup/single-account.md` | only: writing the config, if you choose one account; from `kuei/procedures/agree.md` | 661 |
| `dev-setup/claude-section.md` | only: writing the config the first time; from `kuei/procedures/agree.md` | 412 |
| `kuei/references/trail.md` | only: before the task's first trail row; from `kuei/procedures/agree.md` | 651 |
| `kuei/references/learning.md` | only: a closed tracking issue has a Retro not yet filed; from `kuei/procedures/agree.md` | 2101 |
| `spec/SKILL.md` | only: you ask, or the code contradicts the spec; from `kuei/procedures/agree.md` | 1503 |
| `dev-plan/SKILL.md` | only: you want to design together; from `kuei/procedures/agree.md` | 1838 |
| `how/SKILL.md` | only: a technical question, answered from the code; from `kuei/references/brief.md` | 382 |
| `why/SKILL.md` | only: a technical question, answered from history; from `kuei/references/brief.md` | 314 |
| `kuei/state.py` | task content: run, and its output read, from `kuei/SKILL.md` | — |
| `docs/tasks/<slug>/brief.md` | task content, from `kuei/procedures/agree.md` | — |
| `.kuei/config.yml` | task content, from `kuei/procedures/agree.md` | — |
| `docs/tasks/<slug>/trail.tsv` | task content, from `kuei/procedures/agree.md` | — |
| `.kuei/pitfalls/` | task content, from `kuei/procedures/agree.md` | — |
| `docs/roadmap.json` | task content, from `kuei/procedures/agree.md` | — |
| `docs/spec/` | task content, from `kuei/procedures/agree.md` | — |
| `docs/tasks/<slug>/owner-words.md` | task content, from `kuei/references/brief.md` | — |

## orchestrator: run

`/kuei run`, unattended: cuts tickets, dispatches builders and verifiers, lands each ticket.

<p align="center"><img src="assets/diagrams/visibility-orchestrator-run.png" alt="What the orchestrator, run role reads: kuei/SKILL.md, kuei/procedures/run.md in full, and when needed kuei/references/skills.md, kuei/procedures/agree.md, kuei/procedures/status.md, rs-tell-me-about/SKILL.md, kuei/every-agent.md, kuei/roles/builder.md, kuei/roles/verifier.md, kuei/roles/reader.md, kuei/roles/steward.md, kuei/references/working.md, kuei/references/sessions.md, kuei/references/verdicts.md, kuei/procedures/finish.md."></p>

| File | Read | Tokens |
|---|---|---|
| `kuei/SKILL.md` | in full, as an entry file | 1874 |
| `kuei/procedures/run.md` | in full, as an entry file | 1676 |
| `kuei/references/skills.md` | only: you type help; from `kuei/SKILL.md` | 1097 |
| `kuei/procedures/agree.md` | only: you make a request or talk about the brief; from `kuei/SKILL.md` | 2330 |
| `kuei/procedures/status.md` | only: you type nothing, ask how things stand, or describe a job; from `kuei/SKILL.md` | 1211 |
| `rs-tell-me-about/SKILL.md` | only: you give a topic, a question or #<n>; from `kuei/SKILL.md` | 1008 |
| `kuei/every-agent.md` | only: dispatching an agent, or judging whether a verdict is independent; from `kuei/SKILL.md` | 483 |
| `kuei/roles/builder.md` | only: dispatching a builder: its You are given; from `kuei/SKILL.md` | 1027 |
| `kuei/roles/verifier.md` | only: dispatching a verifier: its You are given; from `kuei/SKILL.md` | 697 |
| `kuei/roles/reader.md` | only: dispatching the reader: its You are given; from `kuei/SKILL.md` | 416 |
| `kuei/roles/steward.md` | only: dispatching the steward: its You are given; from `kuei/SKILL.md` | 259 |
| `kuei/references/working.md` | only: before cutting tickets, and after a resume; from `kuei/procedures/run.md` | 825 |
| `kuei/references/sessions.md` | only: before starting a builder or a verifier; from `kuei/procedures/run.md` | 1498 |
| `kuei/references/verdicts.md` | only: a verdict arrives; from `kuei/procedures/run.md` | 999 |
| `kuei/procedures/finish.md` | only: once every ticket has landed; from `kuei/procedures/run.md` | 2011 |
| `kuei/state.py` | task content: run, and its output read, from `kuei/SKILL.md` | — |
| `Task: <slug>` | task content: the tracking issue, from `kuei/procedures/run.md` | — |

## orchestrator: finish

After the last ticket lands: the spec, the pull request into `main`, its verdict, the steward.

<p align="center"><img src="assets/diagrams/visibility-orchestrator-finish.png" alt="What the orchestrator, finish role reads: kuei/SKILL.md, kuei/procedures/finish.md, kuei/references/verdicts.md, kuei/every-agent.md in full, and when needed kuei/references/skills.md, kuei/procedures/agree.md, kuei/procedures/status.md, rs-tell-me-about/SKILL.md, kuei/procedures/run.md, kuei/roles/builder.md, kuei/roles/verifier.md, kuei/roles/reader.md, kuei/roles/steward.md, spec/SKILL.md, kuei/references/sessions.md, kuei/references/learning.md, kuei/references/working.md."></p>

| File | Read | Tokens |
|---|---|---|
| `kuei/SKILL.md` | in full, as an entry file | 1874 |
| `kuei/procedures/finish.md` | in full, as an entry file | 2011 |
| `kuei/references/verdicts.md` | in full, from `kuei/procedures/finish.md` | 999 |
| `kuei/every-agent.md` | in full, from `kuei/references/verdicts.md` | 483 |
| `kuei/references/skills.md` | only: you type help; from `kuei/SKILL.md` | 1097 |
| `kuei/procedures/agree.md` | only: you make a request or talk about the brief; from `kuei/SKILL.md` | 2330 |
| `kuei/procedures/status.md` | only: you type nothing, ask how things stand, or describe a job; from `kuei/SKILL.md` | 1211 |
| `rs-tell-me-about/SKILL.md` | only: you give a topic, a question or #<n>; from `kuei/SKILL.md` | 1008 |
| `kuei/procedures/run.md` | only: you type run, the state is clean and the brief approved; from `kuei/SKILL.md` | 1676 |
| `kuei/roles/builder.md` | only: dispatching a builder: its You are given; from `kuei/SKILL.md` | 1027 |
| `kuei/roles/verifier.md` | only: dispatching a verifier: its You are given; from `kuei/SKILL.md` | 697 |
| `kuei/roles/reader.md` | only: dispatching the reader: its You are given; from `kuei/SKILL.md` | 416 |
| `kuei/roles/steward.md` | only: dispatching the steward: its You are given; from `kuei/SKILL.md` | 259 |
| `spec/SKILL.md` | only: the task changed the system's shape; from `kuei/procedures/finish.md` | 1503 |
| `kuei/references/sessions.md` | only: starting the verifier; from `kuei/procedures/finish.md` | 1498 |
| `kuei/references/learning.md` | only: a defect matches a pitfall: adding a Seen: line; from `kuei/references/verdicts.md` | 2101 |
| `kuei/references/working.md` | only: the same class of mistake comes back; from `kuei/references/verdicts.md` | 825 |
| `kuei/state.py` | task content: run, and its output read, from `kuei/SKILL.md` | — |
| `docs/spec/` | task content, from `kuei/procedures/finish.md` | — |
| `docs/tasks/<slug>/spikes/` | task content, from `kuei/procedures/finish.md` | — |
| `docs/roadmap.json` | task content, from `kuei/procedures/finish.md` | — |
| `.kuei/pitfalls/` | task content, from `kuei/references/verdicts.md` | — |

## builder

A subagent for one ticket, in its own worktree.

<p align="center"><img src="assets/diagrams/visibility-builder.png" alt="What the builder role reads: kuei/every-agent.md, kuei/roles/builder.md, dev-principles/SKILL.md, dev-prove/SKILL.md, kuei/references/trail.md in full, and when needed how/SKILL.md, why/SKILL.md."></p>

| File | Read | Tokens |
|---|---|---|
| `kuei/every-agent.md` | in full, as an entry file | 483 |
| `kuei/roles/builder.md` | in full, as an entry file | 1027 |
| `dev-principles/SKILL.md` | in full, from `kuei/roles/builder.md` | 470 |
| `dev-prove/SKILL.md` | in full, from `kuei/roles/builder.md` | 1028 |
| `kuei/references/trail.md` | in full, from `kuei/roles/builder.md` | 651 |
| `how/SKILL.md` | only: before changing an unfamiliar area; from `kuei/roles/builder.md` | 382 |
| `why/SKILL.md` | only: a bug-fix ticket, before changing code; from `kuei/roles/builder.md` | 314 |
| `docs/tasks/<slug>/brief.md` | task content, from `kuei/roles/builder.md` | — |
| `docs/spec/` | task content: the areas the ticket touches, from `kuei/roles/builder.md` | — |
| `.kuei/pitfalls/` | task content: only the entries the ticket's Pitfalls: line names, from `kuei/roles/builder.md` | — |
| `.kuei/config.yml` | task content: for test_command, from `dev-prove/SKILL.md` | — |
| `docs/tasks/<slug>/trail.tsv` | task content, from `kuei/references/trail.md` | — |
| `kuei/state.py` | task content, from `kuei/references/trail.md` | — |

## verifier

A new session that built none of the work, judging one head commit.

<p align="center"><img src="assets/diagrams/visibility-verifier.png" alt="What the verifier role reads: kuei/every-agent.md, kuei/roles/verifier.md, dev-verify/SKILL.md, dev-verify/references/checks.md, dev-verify/references/verdict.md, dev-principles/SKILL.md, dev-blast-radius/SKILL.md in full, and when needed why/SKILL.md, dev-verify/references/fix-round.md."></p>

| File | Read | Tokens |
|---|---|---|
| `kuei/every-agent.md` | in full, as an entry file | 483 |
| `kuei/roles/verifier.md` | in full, as an entry file | 697 |
| `dev-verify/SKILL.md` | in full, from `kuei/roles/verifier.md` | 863 |
| `dev-verify/references/checks.md` | in full, from `dev-verify/SKILL.md` | 1354 |
| `dev-verify/references/verdict.md` | in full, from `dev-verify/SKILL.md` | 1609 |
| `dev-principles/SKILL.md` | in full, from `dev-verify/references/checks.md` | 470 |
| `dev-blast-radius/SKILL.md` | in full, from `dev-verify/references/checks.md` | 808 |
| `why/SKILL.md` | only: a change to something that looks deliberate; from `kuei/roles/verifier.md` | 314 |
| `dev-verify/references/fix-round.md` | only: given an earlier verdict (a fix round); from `dev-verify/SKILL.md` | 320 |
| `docs/tasks/<slug>/brief.md` | task content, from `dev-verify/SKILL.md` | — |
| `docs/tasks/<slug>/owner-words.md` | task content, from `dev-verify/SKILL.md` | — |
| `docs/spec/` | task content, from `dev-verify/references/checks.md` | — |
| `.kuei/pitfalls/` | task content: only the entries the ticket's Pitfalls: line names, from `dev-verify/references/checks.md` | — |
| `kuei/research/question_bank.py` | task content: run before posting, and its output read, from `dev-verify/references/verdict.md` | — |

## reader

A fresh subagent that says the brief back before you approve it.

<p align="center"><img src="assets/diagrams/visibility-reader.png" alt="What the reader role reads: kuei/every-agent.md, kuei/roles/reader.md in full."></p>

| File | Read | Tokens |
|---|---|---|
| `kuei/every-agent.md` | in full, as an entry file | 483 |
| `kuei/roles/reader.md` | in full, as an entry file | 416 |
| `docs/tasks/<slug>/brief.md` | task content, from `kuei/roles/reader.md` | — |
| `docs/spec/` | task content: the index only, from `kuei/roles/reader.md` | — |

## steward

A subagent started after the last verdict, recording what the task taught.

<p align="center"><img src="assets/diagrams/visibility-steward.png" alt="What the steward role reads: kuei/every-agent.md, kuei/roles/steward.md, kuei/references/learning.md in full."></p>

| File | Read | Tokens |
|---|---|---|
| `kuei/every-agent.md` | in full, as an entry file | 483 |
| `kuei/roles/steward.md` | in full, as an entry file | 259 |
| `kuei/references/learning.md` | in full, from `kuei/roles/steward.md` | 2101 |
| `.kuei/pitfalls/` | task content, from `kuei/roles/steward.md` | — |
| `kuei/state.py` | task content, from `kuei/references/learning.md` | — |

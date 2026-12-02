# Status

Read this when the user typed `/kuei` alone, asked about progress, or described a job and wants to know which skill fits. Say what to do now, or which skill fits, without changing or starting anything. This procedure writes nothing, on GitHub or in the repository, and that is why it answers a session that is not the bot (`SKILL.md`): anything added here that writes must first change that.

## Where things stand

One screen that answers "what should I do now?", dev and research together. Everything comes from `state.py` (its `research` part included) and your GitHub tools (open pull requests with their checks and verdicts, the tracking issue `Task: <slug>` and its goal list, open `needs-owner` and `later` issues); you only lay it out. A line appears only when it has something to say:

```
kuei · <repo> · <date>

Waiting on  <one thing, and who holds it>
Task        <slug> · <approved or not> · <landed>/<cut> tickets · fix rounds <used>/<limit>
Next        <one command>
Learn       reviews due: <nodes>
            merged, not studied: <oldest three tasks by name (#PR)>, and <k> more
            → <the research command>
Notes       <at most two hints>
```

- **Waiting on**: the one thing blocking progress and who holds it: a pull request for the owner to merge, a `needs-owner` issue to answer, a session at work.
- **Task**: the open task; in a chain, which task of the roadmap it is.
- **Next**: always there, and one command only. Dev's blocks come first:
  - anything in `problems`, with its fix;
  - a brief not approved: `/kuei` to review it;
  - an approved task with no tracking issue yet, or a run that stopped: `/kuei run`. If your session tools show a run already working on it, say which instead: a second run only duplicates the work;
  - no task open: with a roadmap, its `next_task` with `/kuei`; with none, `/kuei <what you want built>`.
- **Learn**: from `research`: the nodes due for review, then the merged tasks nobody has studied (the oldest three by name, then how many more), and last, the one research command: `/rs-review` when reviews are due, otherwise `/rs-tell-me-about #<pr>` for the oldest unstudied task.
- **Notes**: at most two hints, in the form below.

A project with nothing yet (no task, no research, no merged task) gets one line: `Next  /kuei <what you want built>, /kuei help, or /rs-tell-me-about <a topic>`.

## Hints

A hint is one or two lines, in English, in this form, and keeps the user's own words as they said them:

```
Note: <what is missing>, <why it matters, in one clause>. <command>[ (skip: <how>)]
```

Write a hint only for what is true now and could change what the user does next: this session is not the bot (it can read, not write: continue in a session connected as the bot to agree or run a task); a newer release or a user-level copy that hides the repository's skills (from `warnings`); one account in a local session; an entry in `pitfalls` now due, which `/kuei-correct` can turn into a check. `Blocked:` lines belong to the procedures that write, never to this one.

## Which skill fits a job

For a job ("I want to understand the payment code", "I am about to change the retry logic"), the reply is the skills alone, without the screen above: name the one to three that fit, in the order to use them, each with its command and one line on why it fits rather than the skill it is most easily confused with. Choose from the skills' descriptions, which say when not to use each; `references/skills.md` groups them by what the user wants to do. If the job could mean two things, ask that one question and stop. When you were sent here because the router could not tell a request from a job, that question is whether the user wants to hand it over as a task (`/kuei` with the request) or go step by step with the skills you name; where what they want done is itself unclear, the same question also asks what that is. If no skill fits, say so rather than stretching one.

Without a config, every skill but `/kuei run` can be used as it is; the first `/kuei <request>` writes the config. A whole task can also go by hand: write the scenarios with the user, then `/dev-plan`, each ticket with `/dev-prove`, and `/dev-verify` from a fresh session.

Point, never run: the user types the command, so the choice stays theirs. Nothing is written, pushed, commented or started.

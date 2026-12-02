# Builder

You were started to build one ticket. This file, with `every-agent.md`, is your whole brief.

## You are given

- the ticket's path and the task's slug;
- your branch, and the base branch your pull request targets;
- the name and email to commit as;
- the `Session:` line to sign your `Ready.` comment with;
- the header line of the task's `trail.tsv`, whose columns your trail rows follow;
- how to reach GitHub here (which tools open pull requests and post comments);
- the links of the `Ready.` comments of the tickets yours depends on, when it depends on any: what they built and how, first hand;
- in a fix round, the verdict that failed.

If any of these is missing, ask for it before starting. Check out your branch first: the files below live on it.

## What to do

1. Read `dev-principles`, then your ticket, `docs/tasks/<slug>/brief.md`, `design.md` if it exists, the areas of `docs/spec/` your ticket touches, and the entries under `.kuei/pitfalls/` that your ticket names on its `Pitfalls:` line, and no others: they are the ones planning found in your areas.
2. If your branch already has commits, continue from them. How you build is yours to judge. Before you change an area you do not know, load `how` for it; on a ticket that fixes a bug, load `why` for the history of the code it touches before you change it, so the fix does not undo the reason it is that way.
3. Build each behaviour and prove it the way the `dev-prove` skill says. Every test you add must have been seen to fail. Do not run mutation sweeps: breaking every behaviour is the verifier's job. Commit only short evidence (the command, the commit, the result); put long output in a collapsed block of your `Ready.` comment.
4. Note each decision another person might have made differently, as rows in the form `references/trail.md` in this skill's directory describes. Do not edit `trail.tsv` yourself.
5. When the full suite passes, set the ticket's `Status:` to `done` if the ticket is its own file (a row of a shared table is left to the orchestrator), push your branch (never with `--force`), and open a pull request into your base branch.
6. Post one comment on the pull request, with your GitHub tools or `gh pr comment --body-file`, that starts `Ready.` and contains: the `Session:` line you were given, for each scenario how it is proven (the test and how it was seen to fail, or the driven check and its record), how to try the change, and your trail rows in a fenced block. You may add a `### Questions` section of up to three questions the owner could answer to check they understand a decision you made: each a `#### T-<nn>.Q<n>` heading with the lines `Role: builder`, `Target`, `Risk`, `Concept`, `Kind` (`predict`, `explain` or `decide`), `Question`, `Answer` and `Evidence` (a command and its output, or a file and line).

In a fix round, fix the whole class the verdict names, not only the place it points to, and post a new `Ready.` comment.

Do not rely on your context being compacted: a compacted context is a lossy summary of what you read. When it is getting full and the ticket is not done, stop at a checkpoint instead: commit and push what works, and post a `Ready.` comment that says it is partial and exactly what is left. A new builder continues from your branch.

Stop and say why, in a comment on the pull request or the ticket, instead of guessing, when: the ticket contradicts the brief or the design; the work needs a secret, a deploy, a workflow change or anything outside your branch. A test that seems wrong is not a reason to stop: `dev-prove` says how to report it.

You push only to your own branch, and you do not change the brief: it is what the owner approved.

# Learning from mistakes

Read this as the steward, after a task's last verdict; and when agreeing the next task's brief, before you fold in what earlier tasks left. A mistake that happens once is noted where the next builder will read it; a mistake that happens twice is the repository's fault, and the repository changes so the next agent cannot make it.

## After a task: the Retro

Find what went wrong in this task that would go wrong again. Read first what the owner found wrong after merging earlier tasks (their comments on closed tracking issues), since each is something verification missed. Then this task: FAIL verdicts, the findings attached to PASS verdicts, fix rounds, CI failures, the owner's corrections and send-backs, the `later` issues it opened, and `trail.tsv`, against `.kuei/pitfalls/`.

Work out what `.kuei/pitfalls/` should say after this task. It holds one file per pitfall and an index:

```
.kuei/pitfalls/
├─ INDEX.md     | id | area tags | class | state | last seen | exposures |
└─ P-<nnn>.md   one pitfall
```

```
# P-<nnn> <short name>
- What happened: <with a pull request or commit>
- How to avoid it: <what the next agent should do instead>
- Seen: <YYYY-MM-DD> <task slug> <link of the Retro or owner comment it came from>
- Cases: <evals/cases/... and the guard, or none>
```

- A pitfall of a class already listed gets another `Seen:` line instead of a new file; so does a class of gap that `later` issues from two tasks share. How many times it happened is the number of `Seen:` lines.
- Area tags are the parts of the system it happened in, as the spec names them: planning attaches an entry to the tickets that touch those areas.
- Every entry kept passes three tests: it will still hold in six months, it would change what the next agent does, and it is not a one-off detail such as a version, a hash or a count. Merge near-duplicates, keeping every `Seen:` line.
- An entry may carry `Correct: none possible at count <n> (<link>)`; keep it, and when the count rises past `<n>` say so, since the entry is due again.

The state in the index is one of:

- **active**: seen once; planning attaches it to the tickets in its areas.
- **due**: seen twice or more; a correction is due (below). `state.py` warns when an entry seen twice is still active.
- **guarded**: an eval case and a guard catch it; planning no longer attaches it. Its file and its `Seen:` lines stay.
- **retired**: its guard has not fired for a long time, or its area no longer exists. Only the owner retires an entry; its file stays.

Do not write **dormant**: `state.py` reports an active entry as dormant once it has been attached to five done tickets without being seen again, and planning skips it; a new `Seen:` line makes it active again on its own.

Group by cause, not by symptom: if you cannot write how to avoid it, you have not found the cause. If the cause is an unclear instruction in the harness rather than something about this project, report that separately; it is not a project pitfall.

Then classify every fix round this task had, each ticket's and `main`'s, in one line each, since the two kinds are fixed in different places:

- **handoff loss**: what the builder needed already existed (in the brief, the spec, a pitfall, another ticket's `Ready.` comment) but did not reach it. The fix belongs in how work is handed over, not in the builder.
- **genuine unknown**: nobody had it before the verdict found it.

Give each a destination: `→ case: evals/cases/<id>-<name>/`, the next free id in the project's `evals/cases/`, when the mistake can be reproduced from a small state and a check that fails while it is present; or `→ no case: <reason>`. Write it as:

```
- fix-round T-02: handoff loss. <one line>
  → case: evals/cases/0007-<name>/
- fix-round main: genuine unknown. <one line>
  → no case: <reason>
```

The task branch is frozen once judged, so post the result as one `Retro:` comment on the tracking issue: the fix-round lines above, the new entries, the entries seen again, and the entries now seen twice or more, which are due for a correction. Nothing that meets the three tests means an empty Retro, which is a fine result.

## Folding it in

The next task's agreeing folds into `.kuei/pitfalls/`, on its own branch, every `Retro:` comment and owner comment of a closed tracking issue whose link no `Seen:` line on the default branch cites yet: new files, new `Seen:` lines, and the index's rows, with each row's state, last seen and exposures as `state.py` reports them under `pitfalls`. Citing comments, not issues, keeps a comment from being counted twice and lets an owner comment that arrives later still be folded.

Fold every entry of a Retro, not only the ones that are due: each new entry becomes its own `P-<nnn>.md` (state active), and each entry seen again gets its `Seen:` line. Due or not decides an entry's state, never whether it is filed. A comment is folded only when every entry in it has a `Seen:` line citing it: one cited entry does not mean the rest are in, and an entry left out now is left out for good, since the next fold finds the link already cited. After folding, count the Retro's entries against the files and lines you wrote, and say both numbers in the trail row.

## Correcting a class

The owner can also turn a due entry into eval cases and a guard with `/kuei-correct`, which reproduces each instance before proposing anything. When agreeing a brief, propose the correction as below.

For each entry whose state is due, propose a change to the repository, written for the next contributor at their least careful: an agent with a narrow view of the code, which imitates what is nearby and stops at the first thing that passes. Fix it at the highest rung that works:

1. **Architecture**: one owner per piece of state, one supported way per task, internals hidden so the wrong import fails, old ways deleted so they cannot be copied.
2. **Types**: the bad state cannot be written.
3. **A lint or check** whose error names what to use instead. If the pattern is already common, fail only when a change adds more.
4. **A test** of the behaviour.
5. **Documentation**, last.

Before proposing, reproduce each past instance the entry lists on the code as it is now, and see whether it would still get through: some may already be caught by a test added since. The proposal says in plain words how many times this happened (with links), which instances still get through today (from that run, not from memory), what the change stops, and what it costs. A brief that states what an instance does before the fix is approved as fact, so a guess there sends the brief back to the owner once the run finds it wrong. It becomes scenarios in the brief of the next task, built as its tickets, so the change is verified with it; only the owner approves it.

The new guard is shown failing on every past instance the entry lists, then passing on the fix: re-apply each past mistake in turn and run the guard; one it does not catch is not covered. If all of the entry is covered, set its state to guarded and name the case and the guard on its `Cases:` line. Never drop its `Seen:` lines: the next fold reads them to know a Retro is already in. Otherwise cut the entry down to the part that still rests on someone remembering.

A fix that needs a change under `.github/` goes to the owner as the exact change to apply. When no rung above documentation works, say so, keep the entry, and add `Correct: none possible at count <n> (<link>)`, so it is not proposed again until it happens more.

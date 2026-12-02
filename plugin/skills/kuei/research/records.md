# Research records

Read this before a research skill writes anything. Every record lives under `docs/learning/` on the branch `research`, which is never merged and holds nothing else. Research writes no other file and no other branch. It may use any skill that helps it understand (`how`, `why`, `spec`, a dev skill read for what it says), but it never builds or pushes anything outside this branch: what dev made, research only reads.

## The research worktree

Research reads the project where it is checked out and writes only in a separate worktree of `research` at `.kuei/worktrees/research/` (ignored by the project), so the dev checkout is never touched. From the repository root:

```bash
git fetch -q origin
grep -qx '.kuei/worktrees/' .git/info/exclude 2>/dev/null || echo '.kuei/worktrees/' >> .git/info/exclude
if [ ! -d .kuei/worktrees/research ]; then
  if git rev-parse -q --verify origin/research >/dev/null; then
    git worktree add -q .kuei/worktrees/research -B research origin/research
  else   # first use: an orphan branch that holds only docs/learning/
    git worktree add -q --detach .kuei/worktrees/research && git -C .kuei/worktrees/research checkout -q --orphan research \
      && git -C .kuei/worktrees/research rm -rq --cached . && git -C .kuei/worktrees/research clean -fdxq
  fi
fi
git -C .kuei/worktrees/research pull -q --ff-only origin research 2>/dev/null || true
```

Commit there with paths under `docs/learning/` only, named one by one, and push with `git -C .kuei/worktrees/research push origin research`. If the push is refused, say so to the owner and keep the commit; never push anywhere else.

## The tree

```
docs/learning/GLOSSARY.md                 shared across topics
docs/learning/<topic>/MISSION.md
docs/learning/<topic>/RESOURCES.md
docs/learning/<topic>/map.md
docs/learning/<topic>/questions.md
docs/learning/<topic>/reading-notes/<source-slug>.md
docs/learning/<topic>/landscape/<question-slug>.md
docs/learning/<topic>/research-questions/<question-slug>.md
docs/learning/<topic>/grills/<slug>.md
docs/learning/<topic>/learning-records/NNNN-<slug>.md
docs/learning/<topic>/reference/<name>.md
```

`<topic>` is a short lowercase slug the owner agrees to (`raft-consensus`, `task-login-retry`). A topic about one dev task is named `task-<slug>`. Create a file when it first has content, never empty.

## GLOSSARY.md

One glossary for every topic, so a word means one thing everywhere, including on dev's merge card.

```markdown
**Fencing token**: a number that grows with each lease, sent with every write so storage can refuse a stale holder. _Avoid_: lock id, epoch (in this project).
```

- A term enters only once the owner has **used it correctly** in their own words (an explain-back that passed, a correct answer they phrased). Introducing a term is not enough.
- One word per concept: choose one, list the others under _Avoid_.
- A definition is one or two sentences of what it is, using terms already in the glossary.
- Revise an entry in place when understanding changes, and say so in a learning record.

## MISSION.md

Why the owner wants this topic, in their words, one screen at most:

```markdown
# Mission: <topic>
## Why
> <the owner's words, verbatim>
## Success looks like
- <something the owner will be able to do, observable>
## Constraints
- <time, depth, prerequisites, how they like to learn>
## Out of scope
- <what they do not want to chase now>
```

Quote the owner where the section is theirs; never paraphrase their why. A changed mission is edited only with their agreement, and gets a learning record.

## RESOURCES.md

Primary sources only (papers, specifications, standards, source code, official documentation, security advisories), each verified to exist (`rigor.md`):

```markdown
# Resources: <topic>
## Seminal
- <author(s), title, venue, year> · <DOI or stable URL> · retrieved 2026-11-30
  <one line: what it establishes and when to reach for it>
## Lineage
- <work> → builds on <work> (<how>) · <citation link>
## Further
- ...
## Gaps
- <what the mission needs that no primary source found covers>
```

## map.md

What the owner knows, node by node. One table:

```markdown
| Node | Level | Evidence | Brought | Missed |
|---|---|---|---|---|
| Leader election | L3 | 2026-11-30 [explain-back](learning-records/0003-election-terms.md) | 2 | 1 |
```

- **Node**: one concept, named with the glossary's term when it has one.
- **Level**: L0 unknown, L1 heard of it, L2 recognises it, L3 can explain it, L4 can predict with it.
- **Evidence**: the date and a link to what earned the current level. Levels rise **only on evidence**: L1 a reading note of a source that covers it (`rs-read`); L2 a correct multiple-choice answer; L3 an explain-back that passed (`rs-explain-back`); L4 a correct prediction, confirmed by running it (`rs-review`). Nothing else raises a level: a lesson given, a page read aloud, the owner saying "got it".
- **Brought**: how many times the owner raised this node themselves (asked about it, brought a merge-card line to research). Nodes brought twice or more are listed first at the start of the next session.
- **Missed**: how many answers on this node were wrong. It steers practice (more questions here); it never lowers the level.

Dev never writes the map.

## questions.md

The owner's own research questions, verbatim, each with the date and the node it belongs to. Append; never rephrase. Mark one answered with a link to where, without editing its words.

## reading-notes/<source-slug>.md

One per source, written by `rs-read` (its format is there).

## landscape/<question-slug>.md

One per question checked against what research already knows, written by `rs-landscape` (its format is there).

## research-questions/<question-slug>.md

One per falsifiable question the owner shaped, written by `rs-question` (its format is there). `questions.md` keeps the owner's raw curiosity; a research question is what it became.

## grills/<slug>.md

One per grilling, written by `rs-grill` (its format is there): the assumptions a critic attacked and how each ended.

## learning-records/NNNN-<slug>.md

Only turning points, never a log of what was covered (covering something is not learning it). Write one when:

- a misconception was corrected: what the owner believed, what holds, the evidence;
- the owner stated prior knowledge and its depth;
- the mission changed.

```markdown
# <what is now known or changed>
Status: active            (or: superseded by 0007)
Date: 2026-11-30
<one to three sentences: what, and why it changes what comes next>
Evidence: <link or quote>
```

Number by scanning for the highest and adding one. A record is never deleted: a later one that contradicts it sets the old one's `Status:` to `superseded by NNNN`.

## reference/<name>.md

Cheat sheets for later review: the compressed result of a topic (a definition table, an algorithm, the invariants, a command and what it prints). Short, using glossary terms, each claim with its source locator.

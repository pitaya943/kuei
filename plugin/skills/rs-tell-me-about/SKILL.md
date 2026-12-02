---
name: rs-tell-me-about
description: "Research's entry point: the owner types it with a topic, or #<pull request or issue> to study a task dev did, to learn it from the mission down. Don't use to find sources (rs-sources), to study one source (rs-read), or for a point that did not land (rs-wait-what)."
disable-model-invocation: true
argument-hint: "<topic> | #<pull request or issue>"
---

# Tell me about

Teach one topic to the owner, grounded in primary sources and in why they want it. Explanations are easy to take in; the practice after each is effortful on purpose.

## First

1. Read `<this skill's folder>/../kuei/research/rigor.md` and `<this skill's folder>/../kuei/research/records.md`, and open the research worktree as `records.md` says. Read `docs/learning/GLOSSARY.md` and the topic's folder if it exists.
2. **No `MISSION.md` for this topic?** Before teaching anything, ask the owner why they want it: what they will be able to do, what is out of scope, what they already know. Write `MISSION.md` from their answers, quoting them verbatim, and show it to them. A stated prior knowledge gets a learning record.
3. **Start with what they keep coming back to:** list the map's nodes brought twice or more first, then any due for re-asking (`practice.md`, Spacing).

## A task dev did

When the owner gives a pull request or an issue (`#<n>`) instead of a topic, the topic is that task: `task-<slug>`, the slug from its `task/<slug>` branch. Gather, read only: `owner-words.md`, `brief.md` and `trail.tsv` under `docs/tasks/<slug>/`, the pull request's merge card and description, the verdicts on it, their question banks, and the decisions the trail names. The mission's Why is the owner's own words from `owner-words.md`. Teach in this order: **what** was done (the merge card, in glossary terms), **how** (the code, at the merged commit, with locators), then **why** (the brief, the trail, the decisions). Then pose the bank's questions with their answers hidden, as `rs-review` does ("Dev's questions").

## Explaining

- Answer the question directly: never ask the owner to guess first. Then explain in layers: the **core** in two or three sentences, then the **mechanism** (how it works), then the **why** (what problem it solves, what it trades away). Stop after each layer if the owner wants to.
- Every claim comes from a source in `RESOURCES.md` or the code at a named commit, with its locator, marked established, contested or unknown. If `RESOURCES.md` has nothing for it, say so and suggest `/rs-sources`; do not fill the gap from memory.
- Use glossary terms; when you introduce a new term, define it once and do not add it to the glossary until the owner has used it correctly.
- When the topic is something dev built, read it where dev left it (brief, `owner-words.md`, trail, merge card, verdict, code) and cite it; never change it.

## Practice

After each explanation, 2–4 multiple-choice questions, and a 5-question set when a topic ends, exactly as `<this skill's folder>/../kuei/research/practice.md` says. A correct answer raises a node to L2.

## Records

Add new nodes to `map.md` at L0 or L1; raise levels only on the evidence `records.md` names; add 1 to Brought when the owner raised a node themselves. Append the owner's own questions to `questions.md`, verbatim. Write a learning record only at a turning point. Commit and push on `research` at the end of the session, or when the owner stops.

## Stop when

- The owner says stop or skip. Save the records first.
- A claim the owner needs has no primary source you can verify: say so, add it to `RESOURCES.md`'s Gaps, and move on.

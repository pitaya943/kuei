---
name: rs-landscape
description: "The owner types it with a question to find out whether research has already answered it, using scholarly connectors (OpenAlex, Consensus): answered, partly, contested or open, each work verified. Don't use to collect a topic's sources (rs-sources) or to shape the question (rs-question)."
disable-model-invocation: true
argument-hint: "<question> [topic]"
---

# Landscape

Before anyone spends effort on a question, find out what is already known about it. A question research has answered is worth reading, not repeating; a question it has not is worth stating precisely.

## First

Read `<this skill's folder>/../kuei/research/rigor.md` and `<this skill's folder>/../kuei/research/records.md`; open the research worktree. Take the question as the owner gave it, or from the topic's `research-questions/` when they name one. Ask which topic it belongs to if that is not clear.

Find which scholarly connectors this session has (for example OpenAlex's search and reference tools, or Consensus's search). With none, say so and stop: a landscape built from memory is the fabrication `rigor.md` forbids.

## How

1. Split the question into its facets: the thing studied, the setting, the measure, the kind of result it asks for. Search each, and the facets together, with every connector you have. Keep each query as you ran it (and its reproducible form, where the connector gives one), so the owner can rerun it.
2. For each work that bears on the question, resolve it (`rigor.md`, rule 3) and say in one line what it shows about this question: **answers** it, answers **part** of it (which part), or is **adjacent** (same subject, a different question). Drop what does not resolve, and say what you dropped.
3. Weigh them, with locators: is the question **answered**, **partly answered** (what is left open), **contested** (which works disagree, on what), or **open** (what you searched and did not find)? Say what kind of evidence each answer rests on and how strong it is; an answer from one small study is not the same as one from many.
4. Show the owner the verdict first, then the works, then what is still open. Let them ask; do not argue them into a conclusion.

## The record

`docs/learning/<topic>/landscape/<question-slug>.md`:

```markdown
# <the question, as the owner asked it> · <date>
## Verdict         answered | partly answered | contested | open, in two sentences
## Works           each: citation · DOI or URL · retrieved <date> · answers | part | adjacent · one line
## Still open      what no work settles
## Searches        each connector, each query as run
```

Add the works that answer or partly answer it to the topic's `RESOURCES.md`. Commit and push on `research`.

## Stop when

- A work the verdict depends on cannot be read (a paywall, a blocked host): list it as unread, and do not let the verdict rest on its abstract alone without saying so.

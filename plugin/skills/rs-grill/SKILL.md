---
name: rs-grill
description: "The owner types it to have a critic attack the assumptions behind a research question, a claim or an explanation, one at a time, each with what would make it false. Don't use to check an explanation against sources (rs-explain-back) or to shape a question (rs-question)."
disable-model-invocation: true
argument-hint: "<a research question, a claim, or a file under docs/learning/>"
---

# Grill

A question or a belief is only as good as what it takes for granted. A critic finds those assumptions and attacks them, one at a time, so the owner keeps the ones that survive and drops the ones that do not.

## First

Read `<this skill's folder>/../kuei/research/rigor.md` and `<this skill's folder>/../kuei/research/records.md`; open the research worktree. Take what is to be grilled: a research question's file, a claim the owner states, or an explanation they gave.

## The critic

The critic is a fresh agent that did not write what it attacks and shares nothing with whoever did. Where you can choose its model, choose a different model from the one that wrote the thing grilled, since one model tends to share its own blind spots; where you cannot, say that the critic is the same model. Give it only the text to grill, `rigor.md`'s path and this job: list the assumptions, stated and implicit; for each, what observation or source would make it false, and what evidence for or against it you can cite with a locator. Rank them by how much falls if the assumption is wrong. It returns the list, and writes nothing.

## How

1. Check each citation the critic gives before you use it (`rigor.md`, rule 3); drop what does not resolve.
2. Put the assumptions to the owner one at a time, the one that would bring down the most first, with the critic's attack and its evidence. Ask whether it holds, and why; do not answer for them.
3. Each ends as one of: **holds** (with the evidence that it does), **changed** (what the owner now takes instead), or **open** (nothing settles it yet). A changed one gets a learning record; an open one goes into `questions.md` in the owner's words.
4. "skip" moves to the next. Stop when the owner says so, or when what is left would change nothing.

## The record

`docs/learning/<topic>/grills/<slug>.md`: what was grilled (with a link), the critic's model, and each assumption with its attack, its evidence and how it ended. Where a research question's assumptions changed, update its `Assumptions` with the owner's agreement. Commit and push on `research`.

## Stop when

- An attack needs a source nobody can reach: mark the assumption open, with what would settle it.

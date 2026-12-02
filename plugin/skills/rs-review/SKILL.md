---
name: rs-review
description: "The owner types it for spaced practice: re-asks the map's nodes that are due, and poses the questions dev left in its verdicts with the answers hidden until the owner answers. Don't use to learn something new (rs-tell-me-about)."
disable-model-invocation: true
argument-hint: "[topic] [pull request or task slug]"
---

# Review

Retrieval at spaced intervals, and the questions dev left about its own work. The owner answers first, always.

## First

Read `<this skill's folder>/../kuei/research/rigor.md`, `<this skill's folder>/../kuei/research/records.md` and `<this skill's folder>/../kuei/research/practice.md`; open the research worktree. Ask which topic, if not given.

## Due nodes

List the nodes due (`practice.md`, Spacing), brought-twice ones first. For each, ask one question at its level or one above: multiple choice for L1–L2, "explain why" for L3, a prediction for L4. A correct answer renews the Evidence date; a wrong one adds 1 to Missed. Levels never drop.

## Dev's questions

1. Find the question banks: the verdict comments (headed `## Verification:`) on the pull request into `main` for the task the owner names, and the `Ready.` comments on its ticket pull requests. Read them with your GitHub tools; read only.
2. Save each comment's body to a scratch file and parse it with `python3 <this skill's folder>/../kuei/research/question_bank.py --questions-only <file>`, which prints each question without its answer or evidence. The parser is the one definition of the format that writers and readers share; a bank that does not parse is reported to the owner as it is, never repaired by guessing.
3. Pose each question as printed, with its id and target. **Do not reveal, hint at or paraphrase the answer until the owner has answered.** Then run the full parse to show the answer and the evidence.
4. By its `Kind`:
   - **predict**: have the owner predict, then run the evidence command on the code it names (a checkout of the judged commit, never a dev branch you change) and compare. A correct prediction confirmed by the run raises the node to L4, with the run as evidence.
   - **explain**: an answer that matches dev's and its first-hand source raises the node to L3; where they differ, check the source before saying who is right.
   - **decide**: there is no right answer. Set the owner's choice and reason beside dev's in a learning record; no level changes.

   Map each question to the node its `Concept` names (the glossary's term), creating the node if needed, in the topic `task-<slug>` unless the owner names another.
5. Where the run disagrees with dev's answer, tell the owner plainly, with both outputs. Do not comment on GitHub or tell dev: what to do about it is the owner's.

Commit and push on `research` at the end.

---
name: kuei-reflect
description: "Use in a fresh session to read another session's full record and propose what should change: a skill's wording, the spec or a decision, or a check that would have caught it. Only the owner starts it, and it changes nothing until the owner merges. Don't use on the session you are in: start a new one."
disable-model-invocation: true
---

# Reflect

Read what happened in one session, start to finish, and propose what should change so the next session does not need the same correction. Run it in a new session, as with a verifier: a session reflecting on itself defends the choices it made.

## Inputs

Which session to read, from the owner: a cloud session's id, read with your session tools (`list_events`); or, on the owner's computer, the path of its transcript (a `.jsonl` file under `~/.claude/projects/`). If you are that session, stop and say so.

## Done when

You read the whole record, not a summary of it, and listed, each with where in the record it happened:

- **corrections**: the owner told the agent it was wrong, or did something over by hand;
- **discoveries**: the agent found out by trying things what a file could have told it;
- **misfires**: a skill that should have been used and was not, or was used where another fit better;
- **contradictions**: two instructions the agent had to choose between.

For each, you followed only what the record names into the repository (the pitfalls, the project's recorded decisions, its spec, the trail, the skill files), to tell a gap in the instructions from a slip the instructions already cover. A slip already covered gets no proposal.

Each item left over has one proposal, of one of three kinds:

1. **Wording**: a skill's text or description. For the project's own skills and documents, a pull request. For kuei's own skills, a `skill-feedback` issue on the kuei repository with the record's lines quoted and the change you propose, since its skills are not the project's to edit.
2. **A rule**: a change to the spec or to a recorded decision. A pull request with the options and the reason for each, which the owner reviews as strictly as a merge into `main`: it changes what later work is judged against.
3. **A check**: anything a check could enforce. Write it as an eval case for `/kuei-correct` to take up: what went wrong, the smallest state that shows it, and what the check would look at. Do not write the guard here.

Say plainly which items have no proposal and why. An empty list is a fine result.

## How

Read in order and quote the record's own lines; a paraphrase of a correction loses what the owner objected to. Count a correction once even when the owner repeated it. Prefer the smallest change that would have prevented the item, and say what it costs the next reader: every added line is read by every session that reaches that file.

## Stop when

- You cannot read the record.
- A proposal would change something the owner approved (a brief, the spec, a decision): propose it, never apply it.

## Outputs

One reply listing the items and what became of each, with links to the pull requests, issues and case drafts it opened. Nothing changes until the owner merges.

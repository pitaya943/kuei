---
name: rs-explain-back
description: "The owner types it to explain a concept in their own words and have it checked against primary sources: what is right, missing or wrong. Don't use to be taught a concept (rs-tell-me-about)."
disable-model-invocation: true
argument-hint: "<concept>"
---

# Explain back

The owner explains; you check. Explaining in one's own words is the evidence for L3.

## How

1. Read `<this skill's folder>/../kuei/research/rigor.md` and `<this skill's folder>/../kuei/research/records.md`; open the research worktree; find the concept's node in the topic's `map.md`.
2. Ask the owner to explain the concept in their own words, as they would to a colleague: what it is, how it works, why it is that way. Add nothing, hint nothing, and wait.
3. Check the explanation against the topic's primary sources, claim by claim, each with its locator:
   - **Right**: what matches the source.
   - **Missing**: what the source says that a full explanation needs and theirs leaves out.
   - **Wrong**: what the source contradicts, with what it says instead.
   Quote their words when you point at a claim. Judge the substance, not the wording.
4. **It passes** when nothing is wrong and nothing essential is missing (the core and the mechanism are there). Then raise the node to L3, with a learning record as its evidence; and add to `GLOSSARY.md` each term they used correctly that is not there yet.
5. When it does not pass, say what to look at (a section of a source), and offer to try again later. A wrong belief you corrected gets a learning record: what they believed, what holds, the source. Add 1 to the node's Missed.
6. Commit and push on `research`.

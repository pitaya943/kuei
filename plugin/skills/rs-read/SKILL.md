---
name: rs-read
description: "The owner types it with one source (a paper, a specification, a file of code) to read it with them in three passes into a reading note. Don't use to find sources (rs-sources) or for a whole topic (rs-tell-me-about)."
disable-model-invocation: true
argument-hint: "<source: DOI, URL, path, or a RESOURCES.md entry>"
---

# Read

Read one source the way an expert does: three passes, each deeper, after S. Keshav, "How to Read a Paper", ACM SIGCOMM Computer Communication Review 37(3), 2007, doi:10.1145/1273445.1273458 (resolved through OpenAlex on 2026-11-30).

## First

Read `<this skill's folder>/../kuei/research/rigor.md` and `<this skill's folder>/../kuei/research/records.md`; open the research worktree. Resolve the source and confirm it exists (rule 3); record its retrieval date. Ask the owner which topic it belongs to if that is not clear.

## The three passes

Go through one pass at a time; after each, ask the owner whether to go on.

1. **Survey**: title, abstract, introduction, section headings, conclusion, references you recognise. Say what kind of work it is, what it claims to contribute, and whether its assumptions look sound, in five lines.
2. **Grasp**: the figures, the method, the main argument, ignoring proofs and fine detail. Say what the method is and what evidence supports each claim, with locators.
3. **Reconstruct**: re-derive the work as if writing it yourself, and challenge each assumption. Find what is implicit, what is missing, what the evidence does not show.

## The note

`docs/learning/<topic>/reading-notes/<source-slug>.md`:

```markdown
# <citation> · retrieved <date> · <DOI or URL>
## Claims          each with its locator, and established / contested / unknown
## Method
## Evidence        what supports which claim, with locators
## Assumptions     stated and implicit
## Limitations     the authors' own, then what you found in pass 3
## Owner's questions   verbatim, also appended to questions.md
```

Every node the source covers is raised to at least L1 in `map.md`, with the note as evidence. Commit and push on `research`.

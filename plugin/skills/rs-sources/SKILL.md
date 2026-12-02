---
name: rs-sources
description: "The owner types it to find the primary sources for a topic: papers, specifications, standards, source code, advisories. Builds the topic's RESOURCES.md with lineage and citation links. Don't use to study a source already found (rs-read)."
disable-model-invocation: true
argument-hint: "<topic>"
---

# Sources

Find what a topic should be learned from, and record only what is verified to exist.

## How

1. Read `<this skill's folder>/../kuei/research/rigor.md` and `<this skill's folder>/../kuei/research/records.md`; open the research worktree. Read the topic's `MISSION.md` (if there is none, ask the owner why they want the topic first, as `rs-tell-me-about` does) and any `RESOURCES.md`.
2. Start a **background agent** with a fresh context, so the owner can keep working meanwhile. Give it the mission's Why and Success lines, the existing resources, the rigor rules file's path, and this job: find the primary sources (seminal papers, the specification or standard, the reference implementation's source, official documentation, security advisories), not secondary write-ups; for each, the full citation, a DOI or stable URL, one line on what it establishes, the works it builds on and the works that build on it (using a scholarly connector such as OpenAlex where the environment has one: its citation lists, not memory); and the needs it found no source for. It returns a list, and writes nothing.
3. **Verify every citation yourself** before listing it (`rigor.md`, rule 3). Drop any that does not resolve, and say which you dropped.
4. Write `RESOURCES.md` in the format of `records.md`: Seminal, Lineage (each link with its citation link), Further, and Gaps; every entry with its retrieval date and one annotation line. Prefer five sharp sources to thirty. Remove an earlier entry found wrong or off-mission rather than burying it.
5. Show the owner the list and the gaps; commit and push on `research`.

## Stop when

- A source needs access the environment lacks (a paywall, a blocked host): list it with what is missing, unverified, under Gaps, never as a resource.

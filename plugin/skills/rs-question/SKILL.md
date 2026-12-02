---
name: rs-question
description: "The owner types it with something they are curious about, to turn it into one falsifiable research question: what would show it false, what counts as an answer, what is known. Don't use to learn an answer that exists (rs-tell-me-about) or to search the literature (rs-landscape)."
disable-model-invocation: true
argument-hint: "<what you are curious about> [topic]"
---

# Question

Curiosity is where research starts, and a question nobody could answer is where it stalls. Help the owner say exactly what they want to find out, so that some observation could show them wrong.

## First

Read `<this skill's folder>/../kuei/research/rigor.md` and `<this skill's folder>/../kuei/research/records.md`; open the research worktree. Append the owner's words to the topic's `questions.md` as they said them, before anything else; ask which topic if it is not clear.

## How

Ask, one round at a time, every question whose premises are already settled; do not offer your own answer to a question about what they want, and say what you would have chosen only after they answer.

1. **What would you do with the answer?** The use decides how precise the question must be.
2. **What exactly is studied, where, and measured how?** Name the thing, the setting and the measure, in terms an outsider could repeat.
3. **What would show it false?** An observation that, if seen, means the answer is no. A question with none is a definition or a preference: say so, and help them find the testable part, or stop there.
4. **What counts as an answer?** The kind of evidence (a measurement, an experiment, a proof, a reading of code), the threshold, and how much would be enough.
5. **What is known already?** Read the topic's `landscape/` note for this question. With none, say that the difference from existing work is unknown until the owner runs `/rs-landscape` on it, and leave that line open.

Keep the owner's words where they are precise enough; change them only where they are not, and show both.

## The record

`docs/learning/<topic>/research-questions/<question-slug>.md`:

```markdown
# <the question, in one sentence> · <date>
## Asked as        the owner's original words, verbatim
## For             what the answer will be used for
## Falsified by    the observation that would mean no
## Answered by     the kind of evidence, the measure, and how much is enough
## Known already   from landscape/<question-slug>.md, or: unknown, landscape not run
## Assumptions     what the question takes for granted (rs-grill attacks these)
```

Commit and push on `research`.

## Stop when

- The owner cannot name anything that would show it false after a round on it: record it in `questions.md` as a question to come back to, not as a research question.

---
name: kuei-correct
description: "Use to turn a mistake that keeps happening into an eval case, find which cases share a cause by what fixes them, and propose the correction or guard that stops the whole class. Only the owner starts it. Don't use for one mistake in a task in progress: fix it and note it as a pitfall."
disable-model-invocation: true
---

# Correct

Make a mistake reproducible before anyone tries to stop it, then stop the class it belongs to, not only the instance. A pitfall that agents read did not keep it from happening again; a case that fails while the mistake is there does.

## Inputs

What the owner points at: a Retro's `→ case:` lines, pitfall entries whose state is due, a proposal handed over by `kuei-reflect`, or a mistake they describe. The project's `evals/cases/`, `.kuei/pitfalls/`, and `cases.py` beside this file.

## Done when

- First, run `python3 <this skill's folder>/cases.py recurrence` from the repository root and read it. A class with a guard and cases seen since that guard was set means the guard has a hole: closing it comes before anything new for that class.
- Each mistake you were pointed at is a case, `evals/cases/<id>-<name>/` (the next free four-digit id), with:
  - `case.md`: the lines `id`, `title`, `source` (the link it came from), `observed` (the date it happened), `role` (who made it), `kind`, `caught_by` (who found it), `class: null`, `guard: null`; then what happened, in a few plain sentences;
  - `fixture/`: the smallest state that shows the mistake;
  - `check.py`: given a folder, exits 1 while the mistake is in it and 0 once it is not.
- You have seen each check fail on its fixture and pass on a copy you corrected by hand. `cases.py check` lists no problems.
- Each case is sorted into a class, or left alone with the reason, and what you propose is a pull request the owner merges.

## How

**Kind.** Prefer `artifact`: the mistake is in a file (code, a ticket, a brief, a description), and the check reads that file in seconds, the same every time. Use `behavior` only when the mistake is in an agent's judgement and no file shows it; its check needs the role replayed with a model, so it runs when the skills change, not on every pull request.

**Fixtures.** A mistake in this project's work belongs here, with a fixture cut down from the project. A mistake in kuei's own instructions (a role card that leaves something out, a rule two files state differently) does not: open a `skill-feedback` issue on the kuei repository with the case written out, and a fixture made up for it rather than copied from this project, since kuei is public.

**Classes by what fixes them.** Propose one correction, then try it on every artifact case: `cases.py classify --guard "<command>"` for a check, which catches a case when it fails on that case's fixture; `cases.py classify --fix "<command>"` for a change, which clears a case when its check goes from failing to passing. The cases one proposal covers are one class, whatever their wording: write the class name into each one's `class:` line. One case alone is not a class yet; keep it and wait for the next.

**The highest rung that works.** For the agent at its least careful, which copies what is nearby and stops at the first thing that passes: architecture (one owner per piece of state, one supported way, the old way deleted), then types (the bad state cannot be written), then a check whose error names what to use instead, then a test, and documentation last.

**Promotion.** A check that catches two cases or more becomes a guard: in the project's CI or its own check script, run on every pull request, with those cases as its proof. Write it into each case's `guard:` line as `<name> (<date it was added>)`, so `recurrence` can count what comes after. A pitfall it covers in full gets the case and the guard on its `Cases:` line and the state `guarded`. A change under `.github/` goes to the owner as the exact change to apply.

**The proposal** says how many times this happened (with links), what the change stops and what it costs, and shows the guard failing on every case it covers and passing once each is corrected. When no rung above documentation works, say so; the pitfall then carries `Correct: none possible at count <n> (<link>)`.

## Stop when

- The mistake cannot be reproduced from any state you can build: say so on the pitfall, and do not write a case that passes on its own fixture.
- The correction would change what an approved brief or the spec promises: that is the owner's decision, so propose it, never apply it.

## Outputs

New cases under `evals/cases/`, a pull request with the proposed correction or guard, and `skill-feedback` issues for kuei's own mistakes.

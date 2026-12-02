# The brief

Read this when you write a task's brief with the user (`procedures/agree.md`). Turn an idea into a brief that someone could check the finished work against: it is what the user approves, what a design and the plan start from, and what the verifier accepts against.

## Inputs

The user's idea. The repository as it is. `docs/spec/` if it exists: read its index; and `docs/roadmap.json` if there is one (`state.py` names its next task, usually this one), and the areas the idea touches before asking anything.

## Done when

Before any question, you said back in your own words what the user wants: the goal, the problem behind it, the smallest change that would meet it, and one thing you are assuming that they did not say. They confirmed or corrected it.

Every sentence the user said about what they want is in `docs/tasks/<slug>/owner-words.md` (below), and `docs/tasks/<slug>/brief.md` exists with these headings filled in:

- **Goal**: what will be true for the user.
- **Out of scope**: what is deliberately left out. Never empty.
- **Scenarios**: scenarios `S-1`, `S-2`, ... as Given / When / Then, in the user's own vocabulary, with no class, table or file names. When the project has a spec, say for each scenario which area it belongs to and whether it is new, changes one that is there, or removes one.
- **How to try it**: how a person would try the result by hand.
- **Critical areas**: the parts of the system where any change is high risk whatever its size (money, permissions, the data model, ...), named as the user would or by path. The user's call; write None if there are none.
- **Assumptions**: what the scenarios leave open that a user will still run into, each with the default you chose. Think of limits (how long, how large, how many), empty and repeated input, several people at once, how long data is kept. Do not ask about each; decide, and lay the decisions out where the user will see them when approving.

The brief holds its title and these headings, nothing else: no status line, no approval note. Approval lives in the trail (`brief-approved <commit>`), and a brief that says it was approved has been changed since it was approved.

And for every scenario you can name a test that would fail today (or, for one that keeps behaviour unchanged, a test that fails when that behaviour is broken), or a manual step that would show it. No scenario promises more than such a check can show: instead of "all", "any" or "wherever" for what a check covers, say what it looks at.

## How

- Restate first. Use your own words, not the user's phrasing rearranged, and prefer the narrow reading of the request: say what you would leave out. A misunderstanding caught here costs nothing.
- Write a first draft of the brief from what you already know, then ask about the gaps. Keep the file current as answers arrive.
- Ask the user about intent only: who it is for, how they will use it, what done looks like, what counts as failure, what they would be upset to find missing. Do not attach your recommended answer to an intent question: an offered answer is accepted in a word, and the brief then carries your intent in their name. Once they have answered, say what you would have chosen where it differs, and why.
- Do not ask about technical defaults: decide them. Those a user will run into (a limit, what happens on empty input) go under Assumptions. How it is built (a framework, a library, how data is kept inside) is not an assumption about the user: leave it out of the brief, for the design (`dev-plan`), which may change it with a trail row and lists it in the pull request's decisions made without asking. Written into the brief, it becomes something only the owner can change, and a better way found while building then needs their approval. The exception is a technical choice that is hard to undo and that the user would weigh, because it changes what they must run, pay for or maintain: ask that one, with the options, their worst case and your recommendation.
- Ask in rounds: each round, every open question whose premises are already settled, together; a question whose answer depends on another waits for the next round. Look facts up instead of asking them.
- Answer technical questions yourself by reading the repository (`how`, `why`). Do not ask the user what the code can tell you.
- Write the brief in English, whatever language the conversation is in.
- **`owner-words.md`**: each time the user says something about what they want from the product, append it word for word, in the language they used, as one line: the UTC time from the clock, one tag (`goal`, `who it is for`, `out`, `done looks like`, `guess`, `known unknown`) and the words in quotes. Never reword, translate, complete or explain them: the brief is your reading of the user, and this file is what lets them, a reader or a verifier check that reading against what they actually said, so a reading added here hides the very gap it exists to show. A short answer that means nothing alone ("yes", "A") may be followed by `answering: "<your question as you asked it>"`: your words, marked as yours, rather than an account of theirs. Replies about the process (approve it, read it again, go on) are not about the product: they go in the trail, not here, since the merge card quotes this file as what the owner asked for. Add nothing after the `brief-approved` row; a change to the brief after approval reopens it, and new words go in then.

## Stop when

- The user says it is enough. Write what is still unknown under the scenario it affects, as an assumption.
- The idea is several tasks: more than one pull request a person could review closely. Say so, propose the chain as `docs/roadmap.json` (`spec` gives its form), and write the brief for the first only. Order it so that what is hardest to change later comes first, nothing comes before what it depends on, and every task after the first leaves something a user can try. For a large system, recommend that the first task's deliverable be the specification itself (documents only, its scenarios under Not yet built), since every later task starts from it. When the user would rather the first task also build something, do as they say and record that choice in the trail.

## Outputs

`docs/tasks/<slug>/brief.md` and `docs/tasks/<slug>/owner-words.md`. Nothing runs unattended until the user explicitly approves the brief.

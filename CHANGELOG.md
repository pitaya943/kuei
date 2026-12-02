# Changelog

kuei continues the harness formerly published as `shilaycow`. Its history up to shilaycow 0.7.0 is in shilaycow's own CHANGELOG.

## 0.1.2 (2026-12-02)

- **Moving from shilaycow now lists every step.** The steps under 0.1.0 left out converting `.shilaycow/pitfalls.md` into `.kuei/pitfalls/`, without which kuei sees none of a project's lessons and folds its earlier Retros again, and the `.gitignore` line; and they ran `/dev-setup` in a session that cannot have it yet. They now say how to convert the pitfalls, copy the workflow and the `CLAUDE.md` section from the installed skills, and merge the move as admin. Nothing changes for a repository that started with kuei.
- **The verdict workflow runs on comments only.** GitHub now refuses `pull_request_target` on public repositories by default, so `kuei-verdict` failed to start there on every push. It no longer listens for it: every step that decides a head is a comment (the builder's `Ready.`, the verifier's verdict), and a head pushed since has no status, which a required check does not count as passed, so nothing unjudged can be merged. A new push shows the check as expected instead of red. If you turned the verdict check on, copy `.claude/skills/dev-setup/workflows/kuei-verdict.yml` (or the plugin's copy) over `.github/workflows/kuei-verdict.yml` in a pull request, or run `/dev-setup` again, which replaces it. To register the check for the first time, comment on a pull request instead of only opening one.

## 0.1.1 (2026-12-02)

Documents only; the skills behave as in 0.1.0.

- **The pictures match 0.1.** The diagrams in the README and ARCHITECTURE.md still showed the flow before 0.1 and the earlier name. They now show the reader saying the brief back beside your own words, the merge card, `.kuei/pitfalls/`, a builder handing over when its context fills up, `docs/roadmap.json`, and the verdict check as optional.
- **VISIBILITY.md: what each agent sees.** For every role, the orchestrator included, a picture and a table of what it reads in full when it starts, what it reads only when a condition holds, and roughly how many tokens it starts with. It is generated from the skills' text.
- **README and ARCHITECTURE.md** say what 0.1 does: the first `/kuei` writes the config and the `CLAUDE.md` section, the ruleset and the verdict check come from the optional `/dev-setup`, and a repository set up with shilaycow follows the 0.1.0 entry below.

## 0.1.0 (2026-12-02)

- **New name: kuei.** The one command is `/kuei`. The skills you call on their own are now `/how`, `/why` and `/spec`, and `/dev-plan`, `/dev-prove`, `/dev-principles`, `/dev-try-it`, `/dev-verify`, `/dev-blast-radius` and `/dev-setup` (`/kuei:…` as a plugin). The state folder is `.kuei/`, the verdict workflow is `kuei-verdict` and the status it posts is `kuei/verdict`. The skills come from the `kuei` repository.

  The installer and the setup script treat the folders `kuei`, `how`, `why` and `spec`, and every `dev-*`, `rs-*` and `kuei-*` folder under `.claude/skills/`, as the harness's own, and replace them. A skill of your own with one of those names would be removed: rename it first.

  To move a repository set up with shilaycow, in one pull request, best between two tasks (no `task/` branch open):

  1. Install kuei with the command in the README. It removes the `shilaycow`, `sc-*` and `shilaycow-*` folders from `.claude/skills/`. It cannot tell which shilaycow version you had, so it prints no earlier upgrade steps.
  2. `git mv .shilaycow .kuei`, and in `.gitignore` change `.shilaycow/worktrees/` to `.kuei/worktrees/`.
  3. Convert `.kuei/pitfalls.md` into `.kuei/pitfalls/`, below, and delete the file. Without this, kuei sees none of those lessons, and its next `/kuei` folds every earlier Retro again.
  4. Replace `.github/workflows/shilaycow-verdict.yml` with a copy of `.claude/skills/dev-setup/workflows/kuei-verdict.yml`, and the `## shilaycow` section of `CLAUDE.md` (or `AGENTS.md`) with a copy of `.claude/skills/dev-setup/claude-section.md`. Copy them from the skills step 1 installed: a session started before this pull request is merged does not have `/dev-setup` yet.
  5. Search the repository for `.shilaycow` and `pitfalls.md` outside `docs/tasks/`, and point what you find to the new paths.
  6. No verdict judges this pull request, since `main` still runs the shilaycow workflow: merge it as admin. Then change the ruleset's required status from `shilaycow/verdict` to `kuei/verdict`. GitHub offers a check there only after it has run once, so first open a pull request that changes one line and comment on it, wait for its red `kuei/verdict`, then add the check (source GitHub Actions) and close that pull request without merging. Until you do, every pull request stays red, since nothing posts the old status any more.

  Converting `pitfalls.md`: each entry (`## <title>`, `What happened`, `How to avoid it`, `Count`, `Sources`) becomes `P-<nnn>.md` in the form `.claude/skills/kuei/references/learning.md` gives, with a row in `INDEX.md`:

  - One `Seen:` line per task the entry was seen in, dated by its latest source, naming the task, and citing every source link of that task on the line. The task of a link is its pull request's `task/` or `work/` branch, or its tracking issue's `Task: <slug>` title; its date is the comment's. kuei folds every `Retro:` comment no `Seen:` line cites yet, so every link must survive.
  - The state follows shilaycow's `Count`, which counted instances, not tasks: two or more is `due`, one is `active`. Keep the count in `What happened`.
  - An entry under `## Guarded` is `guarded`, its guard in `Cases:`; an entry both guarded and still listed above it stays `due`, in one file.
  - Area tags name the `docs/spec/` areas it happened in. `exposures` starts at 0.

  `state.py` then lists every entry under `pitfalls` with no warning.

  If your environments install the skills with a setup script instead, replace the script with the one in the README. If you move to skills in the repository instead (step 1), remove the script from every environment you start the repository's sessions in: skills under `~/.claude/skills/` win over the repository's, so a session started while it stays still runs shilaycow.

- **No setup step before the first task.** The first `/kuei <request>` asks one question (one GitHub account or two), then writes `.kuei/config.yml` and the `CLAUDE.md` section on that task's branch, and they reach `main` with its pull request. Answer no and nothing is written; every other skill still works. `/dev-setup` is optional: it adds the boundary on GitHub (the ruleset, labels, deny rules, optional checks), and `/kuei` says so once when no ruleset protects `main`.

- **`/kuei` also starts research, and `/dev-task` is another name for it.** `/kuei <a topic>` or `/kuei #<pull request or issue>` goes to `/rs-tell-me-about`. When something stops a run or a write, the reply is one `Blocked:` line that says what is missing, why, and the command that fixes it.

- **`/kuei` alone is one screen: what to do now.** Waiting on, the open task, one Next command, then what research has due and the merged tasks nobody has studied yet, and at most two hints, each line only when it has something to say. Hints share one form: `Note: <what is missing>, <why it matters>. <command> (skip: <how>)`.

- **`/rs-grill`: a critic attacks your assumptions.** A fresh agent, a different model where the session can choose one, lists what a question, claim or explanation takes for granted and how each could be false; you answer them one at a time, and each ends as holds, changed or open.

- **`/rs-question`: from curiosity to a research question.** It asks, without suggesting answers, what you would do with the answer, what is studied and measured, what observation would show it false and what counts as an answer, and records the question beside your original words, with what `/rs-landscape` found is already known.

- **`/rs-landscape`: has this question been answered?** It searches with the scholarly connectors the session has (such as OpenAlex or Consensus), verifies every work, and says whether the question is answered, partly answered, contested or open, with the queries kept so you can rerun them. With no connector it says so and stops.

- **Research: learn what dev built, and anything else.** Six `rs-*` skills, each started only by you: `/rs-tell-me-about` teaches a topic from why you want it, or a task dev did (`#<pull request or issue>`: what it did, how, then why, then the questions its verdict left, answers hidden); `/rs-sources` finds primary sources and checks each exists; `/rs-read` reads one source in three passes; `/rs-explain-back` checks your own explanation; `/rs-wait-what` re-explains the last point; `/rs-review` is spaced practice and dev's questions. Every claim is traced to a first-hand source with a locator, and every citation is checked to exist. Records live on a branch `research` that is never merged.

- **`/kuei-reflect`: learn from a session.** In a new session, it reads another session's whole record (by id in the cloud, by transcript file on your computer) and lists where you corrected the agent, what it found out by trying things, a skill that misfired and instructions that contradicted each other. Each becomes a proposal: wording (a pull request, or an issue for kuei's own skills), a rule (a pull request with options), or a check (an eval case for `/kuei-correct`). It changes nothing until you merge. Only you start it.

- **`/kuei-correct`: mistakes become eval cases.** A mistake that keeps coming back becomes a folder under `evals/cases/` with the smallest state that shows it and a check that fails while it is there. `cases.py` replays them: which cases one proposed guard catches or one correction clears (those are one class), and which classes recurred after their guard was set, read before anything new is proposed. A check that catches two cases or more is proposed as a guard. Only you start it.

- **Pitfalls are a folder, and each ticket gets only the ones that matter to it.** `.kuei/pitfalls.md` becomes `.kuei/pitfalls/`: an `INDEX.md` table (id, area tags, class, state, last seen, exposures) and one `P-<nnn>.md` per pitfall, with one `Seen:` line each time it happened. There is no cap of 30. `dev-plan` attaches the entries whose areas a ticket touches to its `Pitfalls:` line, and its builder and verifier read only those. An entry is active, due (seen twice; a correction is due), guarded (a case and a guard catch it) or retired (you decide). `state.py` reports each entry's sightings and exposures, and an active entry attached to five done tickets without recurring as dormant, until it is seen again.

  To move an existing `.kuei/pitfalls.md`, in the next task's branch: make one `P-<nnn>.md` per entry, numbered in the file's order, with its what happened and how to avoid it, one `Seen:` line per source it lists (the date the source was posted, the task's slug, the link), and its `Correct:` line if it has one; give each a row in `INDEX.md` with area tags from where it happened, state `due` if its count is 2 or more and `active` otherwise; make each line under `## Guarded` an entry with state `guarded` and its guard on the `Cases:` line; then delete `.kuei/pitfalls.md`. Run `state.py` and fix any warning it gives about the index.

- **Fewer, larger tickets where the work is connected.** `dev-plan` cuts by what can be verified on its own and run in parallel; dependent work that fits in one builder's context stays one ticket, and a ticket is sized by what its builder will read: `dev-plan/size.py` adds up the builder's start, the files the ticket reads and changes and its test output, and notes a start over 30K tokens or a ticket over 100K. The count is an estimate from characters and only warns.

- **Builders hand over instead of running long.** A builder whose ticket depends on another reads that ticket's `Ready.` comments itself. When a builder's context is getting full, it commits, says in a partial `Ready.` exactly what is left, and a new builder continues on the same branch. Uncommitted changes in a builder's worktree belong to that builder; the orchestrator does not commit them.

- **Questions to check you understand what you merge.** The verdict on a task's pull request now ends with `### Questions` about what you are about to accept (predict what a command prints, explain what a guarantee rests on, or choose between designs), each with its answer and evidence, more of them the riskier the work. A builder may add up to three about its own decisions.

- **A merge card on top of every task's pull request.** One screen: the verdict, how many scenarios are met, whether what you said done looks like is met, what is now guaranteed and under which conditions, one command to try it, the decisions made without you, what is not covered and whether anything needs you. The verdict lines are the verifier's, filled in after the last verdict by editing the description.

- **Your own words are kept.** While agreeing a brief, everything you say about what you want is appended word for word to `docs/tasks/<slug>/owner-words.md`, and you see it beside the reader's account of the brief before approving. Questions about intent no longer come with a suggested answer; the agent says what it would have chosen only after you answer, decides technical defaults itself and lists them under Assumptions, and asks in rounds, each with every question whose premises are settled.

- **Only the boundary is a hard rule.** The five lines under "The boundary" in `/kuei` (main is yours, ask before what cannot be undone, the brief is what you approved, every pull request into main is judged independently, you can stop a run) are not the agent's to judge. Every other rule is advice that comes with its reason: where one does not fit, the agent does what serves the reason and records what it did in the trail. A run blocked by a problem it can fix inside the boundary says so and offers the fix, such as a small pull request for you to merge.

- **Builders' worktrees live beside the checkout.** They move from `.kuei/worktrees/T-<nn>/` to `../<repository>.kuei-worktrees/T-<nn>/`, and a verifier's worktree goes beside its checkout too. Inside the checkout, a build read the outer `tsconfig.json` and a test run picked up another builder's unfinished tests. Before landing a ticket, the tests run in the task branch's checkout, and a failure is explained before anything else is tried. `.kuei/worktrees/` stays in `.gitignore` for the research worktree. Nothing to move: worktrees are made fresh for each ticket. In a local session in the default permission mode, writing beside the checkout may ask for approval.

- **How it is built stays out of the brief.** A brief's Assumptions hold only what a user will run into (limits, empty input); the choice of a framework or a library goes in the design, which may change it with a trail row and lists it under the decisions made without asking. You are asked only about a technical choice that is hard to undo and changes what you run, pay for or maintain. Whatever an approved brief does say, a design asks you before departing from it.

- **Approving a brief shows you your own words.** The reader's account of the brief comes with the lines of `owner-words.md` themselves beside it, and its trail row waits for your answer. `owner-words.md` keeps only what you said about the product, with nothing added; a short answer may carry the question it answered. The merge card's `Your words` quotes only what you said done looks like, and `Needs you` lists every call the verdict or the description leaves to you.

- **Every lesson in a Retro is filed.** The next task folds each entry of a Retro into its own `P-<nnn>.md` or `Seen:` line, due or not, and counts them against the Retro in the trail. Before a correction is proposed, each past instance is rerun on the current code, so the brief says what still gets through.

- **Smaller fixes.** A task branch starts from the remote's `main` after a fetch. A prototype you try before approving a brief goes on a `spike/` branch, not into `main`. `dev-plan` points to `size.py` for each ticket. A roadmap entry's `pr` may be `"#12"` or `12`. `trail.tsv` rows carry no double quote, so GitHub shows the file as a table, and `state.py` warns about rows that do.

- **The Retro sorts every fix round.** Each one is a handoff loss (what the builder needed existed but did not reach it) or a genuine unknown, with where it goes next: an eval case to write, or the reason there is none.

- **`/dev-setup` is clearer about order.** It writes `fix_rounds: 2` without asking; it no longer tries to create labels from a cloud session, which cannot, and asks you to create them; and it says that requiring `kuei/verdict` comes after you merge the setup pull request, then checks it.

- **The verdict check and the skill check are options.** `/dev-setup` no longer installs the verdict workflow by default: it says what each check stops and costs, and installs only what you pick. The skill check (a pull request that changes the harness's skills is red unless they match the release) now runs only where `.kuei/config.yml` says `check_skills: true`.

  A repository set up with shilaycow already has the workflow, which keeps working. To keep the skill check, add `check_skills: true` to `.kuei/config.yml` in the same pull request as the steps above; without that line the workflow no longer compares the skills.
- **A resumed run counts tickets and fix rounds correctly.** A ticket branch made for a builder that has not committed yet no longer counts as landed: only a ticket merged into the task branch does. A scope listed as out of fix rounds has no round left to start, but the round already started still runs to its verdict.
- **A test that seems wrong no longer stops the builder.** `dev-prove` leaves the test as it is and says what is wrong with it in the report and the trail; whoever judges the work decides.
- **Writing a spec first and designing high-risk work first are recommendations.** In a project with no `docs/spec/`, the first task is advised, with the reason, to write one before building; designing a high-risk ticket before building it is advised the same way. Skipping either is allowed and recorded in the trail. A high-risk ticket is still verified on its own.
- **A run no longer builds guards on its own.** When the same kind of mistake comes back during a run, the run fixes it and records it in `.kuei/pitfalls/`; the guard against it is proposed in the next task's brief, for you to approve, instead of being added mid-run.

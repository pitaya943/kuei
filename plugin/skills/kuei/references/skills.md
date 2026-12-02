# Skills, by what you want to do

Show this list as it is when the user asks for help, or in manual mode when they need to know what they can call. Each row is a command the user types; nothing here runs anything. Installed as a plugin, a command is spelled with the plugin's prefix: `/kuei:how` for `/how`, `/kuei:kuei` for `/kuei`. Where the user typed the command with that prefix, show the list with it.

## I want to understand

| Command | Use it when |
|---|---|
| `/how` | you need to know how part of the system works now, before changing it or to decide where new code belongs |
| `/why` | you need to know why something is the way it is, from the record, before undoing an earlier decision |
| `/spec` | you want `docs/spec/` to describe what the whole system does, or to check an area of it against the code |

## I want to change something

| Command | Use it when |
|---|---|
| `/kuei` | you hand over a whole task that should end in a pull request: it agrees a brief with you; then `/kuei run` builds it unattended (auto mode) |
| `/dev-task` | the same as `/kuei`, under the name a developer looks for |
| `/dev-plan` | a brief is approved: design the shape where the scenarios leave it open, then cut the work into tickets |
| `/dev-prove` | you build a behaviour and must prove it, with a test seen to fail or a recorded run of the real app |
| `/dev-principles` | you choose between two designs, or want a change to be the smallest that works and easy to maintain |
| `/dev-try-it` | your project needs its own skill that starts the real app and drives it as a user would |

## I want to check nothing broke

| Command | Use it when |
|---|---|
| `/dev-verify` | a pull request needs a PASS or FAIL from a session that built none of it: run it in a fresh session |
| `/dev-blast-radius` | a change to shared code could break something elsewhere |

## I want to learn

Each keeps its records on the branch `research`, which is never merged, and cites a first-hand source for every claim.

| Command | Use it when |
|---|---|
| `/rs-tell-me-about` | you want to learn a topic, or study a task dev did (`#<pull request or issue>`): it starts from why you want it |
| `/rs-question` | you are curious about something and want it as one question an observation could prove wrong |
| `/rs-grill` | a critic should attack what a question, claim or explanation takes for granted, one assumption at a time |
| `/rs-landscape` | you have a question and want to know whether research has already answered it |
| `/rs-sources` | a topic needs its primary sources found and checked to exist |
| `/rs-read` | you want to read one source with the agent, in three passes, into a note |
| `/rs-explain-back` | you explain a concept in your own words and want it checked against the sources |
| `/rs-wait-what` | the last explanation did not land: the same point again, more simply |
| `/rs-review` | it is time to practise what is due, or to answer the questions dev left about its work |

## I want the agents to stop repeating a mistake

| Command | Use it when |
|---|---|
| `/kuei-reflect` | after a session that needed correcting: read its whole record in a new session and propose what should change (wording, a rule, or a check) |
| `/kuei-correct` | a mistake keeps coming back: make it an eval case, find which cases share a cause, and propose the correction or guard for the whole class |

## I want to set up auto mode

| Command | Use it when |
|---|---|
| `/dev-setup` | once per repository, for the bot, the ruleset and the config that `/kuei` and `/kuei run` need; again to upgrade the skills to the latest release or to check the settings still hold |

`/kuei` with nothing after it says where the open task stands, and with a job described ("I am about to change the retry logic") names the skills that fit it. Every other command works in manual mode, without `/dev-setup`; handing over a whole task with `/kuei` needs auto mode.

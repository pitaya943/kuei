# One account or two

Auto mode works best with two GitHub accounts: the owner's, and a bot's with the Write role that the agent's sessions act as. With one account, the agent acts as the owner. That is allowed once the owner has read what it costs and accepted it on the record.

## What each choice stops

These are what GitHub, the cloud session's GitHub proxy and Claude Code do, not what the agent is asked to do.

| What the agent could do | Two accounts | One account, cloud session | One account, local session |
|---|---|---|---|
| Change settings or rulesets, delete the repository | refused: the bot has Write only | refused by the cloud session's GitHub proxy | **not stopped**: the agent holds the owner's admin rights |
| Delete `main` | refused by the ruleset | refused by the proxy and the ruleset | refused by the ruleset, which the agent can remove first |
| Push to `main`, force-push `main` | refused by the ruleset | refused by the ruleset | refused by the ruleset, which the agent can remove first |
| Merge a pull request into `main` | refused: it needs the owner's approval or merge | **not stopped**: the owner's bypass applies to the agent too | **not stopped** |

In every case the agent is told never to merge into `main`, and the deny rules in `.claude/settings.json` refuse `gh pr merge` and the GitHub tools that merge. With one account those are the only things between the agent and a merge, and another way of calling the same API gets past them. A merge can be reverted; a deleted repository cannot.

The ruleset needs a public repository, or a plan that offers rulesets on private ones.

## Recording the choice

Say the table to the owner in plain words, with the column that fits how they will run sessions, and ask whether they accept it. Only an explicit yes counts: having no second account, or asking to go on, is not one. Only then:

- `.kuei/config.yml` gets `bot:` set to the owner's login and the line `single_account: accepted`. Their yes is what allows the line; merging the setup pull request that adds it keeps that acceptance in the history.
- Item 1 of the setup (the bot collaborator) does not apply; the rest do.
- Every `/kuei run` repeats the risk as a warning, and the run lists it on its tracking issue.

When the owner later adds a bot account, run setup again: `bot` becomes the bot's login and `single_account` goes.

# skills

Five agent skills from the playbook that runs my Grok Bot agent fleet, cleaned for public use. They are plain Markdown files, so they work on any agent harness that can load a `SKILL.md` or take instructions as a system prompt.

Author: **LachieFREEDOM** · License: MIT

Each skill is one folder with one `SKILL.md`. Private configuration, ids, names and live data are not included. Where a skill needs a place to keep state, it says "a database you can read and write" and works with any table store.

*Part of the CyberFreedom agent-ops stack alongside [switchboard](https://github.com/LachieFREEDOM/switchboard), [contracts](https://github.com/LachieFREEDOM/contracts), [pulse](https://github.com/LachieFREEDOM/pulse), [capacity-governor](https://github.com/LachieFREEDOM/capacity-governor), and [sprint](https://github.com/LachieFREEDOM/sprint).*

## Works with / tested on

- **Harness-agnostic:** Grok Bot, OpenClaw, Hermes Agent, Claude Code, Codex, OpenCode, or anything that reads Markdown instructions.
- **Tested on:** the validation suite in this repo (structure, front matter, privacy scan) on Python 3.13, standard library only (it uses nothing newer than 3.9 syntax).
- **Author-reported use:** these skills run my own agent fleet (the fleet itself is private and not in this repo).

## The skills

| Skill | What it does | File |
| --- | --- | --- |
| life-commands | Turns short spoken commands ("remember this", "done", "I'm overwhelmed") into a task store. An item only counts as saved after a fresh read-back with a stable number. Agent suggestions stay proposals until the owner says yes. | [life-commands/SKILL.md](life-commands/SKILL.md) |
| client-session | One client per conversation. The client's row is the record and chat memory is scratch. Opens from the row, closes by rewriting current state and reading it back. | [client-session/SKILL.md](client-session/SKILL.md) |
| bot-design-v2 | How to design an agent: outcome versus process, unwritten rules, owner-first (extend before you create), a four-field profile, wake triggers, and verified routines. | [bot-design-v2/SKILL.md](bot-design-v2/SKILL.md) |
| crosscheck | Independent falsification. A second run on a different model family checks a claim against a source hierarchy and separates observation, inference and opinion, with a confidence score and an explicit UNVERIFIED list. | [crosscheck/SKILL.md](crosscheck/SKILL.md) |
| visual-story | Plans an infographic series around one idea per image. Chooses a visual device for each beat, defaults to light mode, renders HTML or SVG to PNG, and checks that the images make sense on their own. | [visual-story/SKILL.md](visual-story/SKILL.md) |

## Use a skill

Copy the skill's folder into wherever your harness loads skills from, or paste the body of `SKILL.md` into your agent's instructions. The front matter has a `name` and a `description` that starts with "Use when", so an agent can decide when to load it.

## Why these five

Each one is a rule about trust rather than a prompt trick:

- **life-commands:** "saved" is a claim, so prove it with a read-back.
- **client-session:** one record per client, so nothing leaks between clients.
- **bot-design-v2:** default to zero new agents, and an agent is four fields.
- **crosscheck:** the author never certifies its own answer.
- **visual-story:** a picture that needs a caption has not explained itself yet.

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The suite checks that every skill has valid front matter, stays under a size limit, is listed here, and passes a privacy scan (no emails, hosts, addresses, ids, keys or private names). CI runs the same command.

Released under the [MIT License](LICENSE) © 2026 LachieFREEDOM.

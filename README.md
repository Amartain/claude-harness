# claude-harness

Everything I built on top of Claude Code so it works the way my brain does across projects.

This is my personal setup—highly specific to my habits, my projects, and Windows. I am sharing it as a reference rather than a product to install. Browse through the pieces, or hand this repo to your Claude and see what you can take away for your own workflow.

> **Is it a harness?** Strictly speaking, Claude Code is the harness: the program that runs the model, gives it tools and keeps it in a loop. This repo is everything I layered on top of that. "Harness" is what most people call setups like this, so I went with it.

## The foundation: KISS and NO FOMO

Everything here builds on **KISS** (**K**eep **I**t **S**imple, **S**tupid) and **NO FOMO** (**N**otes **O**utsourced, **F**low **O**ver **M**emory **O**verwhelm).

Both human memory and model context are unreliable across sessions. Anything that relies on someone remembering to ask, save, or repeat a rule eventually slips. Instead, the structure holds the state:

| Level | How state is handled |
| --- | --- |
| Me | Everything waiting on me sits in one linked, capped queue so nothing gets lost in chat. Learnings route to my personal notes without my asking. |
| Claude | Anything repeated becomes a skill or a hook. Lessons are saved when they happen, and open questions go straight into a hand-off note or queue rather than staying in chat. |
| The harness | Features earn their place only when they take something off someone's mind. Every list has a size cap and an archive drain so the lists themselves do not become overwhelm. |

## How it is structured

The setup separates **how I work** (this repo) from **what each project knows** (a private brain repo):

| Path | Role |
| --- | --- |
| `CLAUDE.md` | Global working rules and plain-writing agreements imported into `~/.claude/CLAUDE.md` |
| `plugin/skills/<name>/SKILL.md` | 25 slash-command skills (`/harness:<name>`) covering the session loop (`plan-step`, `build-card`, `baton`, `retro`, `startup`, `close`, `grow`), tidiness (`learn`, `new-rule`, `doc-edits`, `commit`, `new-project`), quality (`bug-hunt`, `visual-check`, `licence-check`, `library-check`, `python-conventions`, `python-design-patterns`, `readable-code`), data and ML/CV (`eda`, `ml-cv`), writing (`written-for-humans`), research or notes (`research-step`, `dev-journal`), and learning by questions (`socratic-mentor`) |
| `plugin/hooks/` | Python hooks for daily start-up checks, a pre-tool guard before risky commands or credential access, and activity timestamps |
| `plugin/templates/` | Starting markdown templates for a project's hand-off baton, plans, decisions, queues and inbox |
| `tools/` | Standard-library Python helpers: `install.py`, `code_map.py`, `check_file_length.py`, `log_estimate.py` and `calibrate.py` |
| `examples/brain/` | A small made-up example (`weather-dashboard`) showing how the separate private brain repo looks after a few sessions |
| `tests/` | `pytest` tests for the hooks and tools |
| `CHANGELOG.md` | Version history |

Each project repo holds only code. Its `docs/` folder is a directory junction into a private **brain** repo (`brain/<project>/docs/`), keeping plans, decisions, and session hand-offs out of the project's git history while staying right where Claude expects to find them.

## Choices and reasons

* **Harness is read-only for Claude; brain is free rein:** Asking an agent to "remember" rules usually leads to bloated, stale instructions. Here, Claude proposes harness edits in one line plus an entry in `<brain>/_harness/inbox.md`, and I decide before anything changes. The private brain repo is open for Claude to write and commit freely, with git history as the safety net.
* **Short hand-off batons instead of long context:** Each session closes by overwriting `docs/handoff.md` (kept under 25 lines) with what is green, what not to touch, and the single next step. The next session reads only the baton and the active plan card.
* **Debugging like backpropagation (`bug-hunt`):** Guessing a cause and patching forward wastes hours. `bug-hunt` starts at the wrong output and steps backwards one hop at a time until finding the exact boundary where the value was still right, checking real library source when needed.
* **Model split by job:** Opus handles planning and complex or creative build cards, Sonnet handles standard cards and batons, and Haiku handles confirmed doc edits without touching code.
* **Guard hooks over prompt rules:** Prompt instructions can be forgotten mid-session; a pre-tool hook reliably pauses before `git stash`, `git add -A`, force pushes, in-place shell rewrites (`sed -i`, `node -e`) or touching `.ssh`, `.aws` or `.env`.
* **Origins:** Splitting the harness from project knowledge came from Protex AI's Budapest meetup [Harness Engineering, Safe Agents, and Computer Vision](https://www.meetup.com/protex-ai-budapest/events/317268433/) (17 Nov 2026). `socratic-mentor` is inspired by and adapted from [socrates-skill](https://github.com/bevibing/socrates-skill) by RoundTable02. Everything else comes from Anthropic's Claude Code docs and my own trial and error.

## Status

Personal, opinionated, and Windows-only setup, currently at plugin version 0.4.3 (2026-12-05). No licence is granted for direct reuse—ask me first, though you are welcome to borrow concepts for your own setup. `plugin/skills/python-design-patterns` is third-party under the MIT licence, and `plugin/skills/socratic-mentor` is adapted from MIT-licensed work (see each one's `SOURCE.md`).

# claude-harness

Everything I put on top of Claude Code so it works the way I work, in every project: rules, skills, hooks, a few
tools, and a separate private "brain" where each project's memory lives.

> **Is it a harness?** Strictly speaking, Claude Code *is* the harness: the program that runs the model, gives it
> tools and keeps it in a loop. This repo is everything I layered on top of that. But "harness" is what most
> people call setups like this, so I went with it.

---

## Why

I use Claude for most of my code these days. Out of the box, a few things kept biting me:

- **It forgets.** Every session starts from zero. It re-asks things I already decided, or quietly decides them
  differently this time.
- **I repeated myself.** The same instructions (plan first, plain writing, test what you touch) copy-pasted into
  every project, and the copies drifted apart. At one point three projects had three versions of the same rules.
- **It edits its own rules.** Ask an agent to "remember" something and it rewrites your instructions with its
  own guesses. Rules pile up, go stale, and nobody notices.
- **Estimates were fantasy.** First guesses ran about 3x too long, visual work about 5x.
- **I want to learn, not just ship.** Some parts I want to build myself, with Claude explaining, not doing.

## Goals

- **One way of working**, written once, used by every project.
- **Memory that survives sessions**: decisions, plans and a short hand-off note, in plain markdown.
- **I stay in charge of the rules.** Claude proposes; I decide.
- **The right model for the job**: Opus plans and for anything creative / complex, Sonnet builds, Haiku does the small doc edits. Fewer tokens.
- **Honest numbers**: every estimate is logged next to the real time, and the next plan is calibrated on that.

## The biggest lesson: NO FOMO

**N**otes **O**utsourced, **F**low **O**ver **M**emory **O**verwhelm.

It started with forgetting my own way of working. I grow code in stages, one script first, and I debug by reading backwards from the wrong value, like backpropagation (more under `bug-hunt` below). Halfway through a project I noticed I had stopped doing both, because nothing reminded me. Claude forgot the same way: lessons from one session were gone in the next unless I remembered to say "save that".

If I have to remember to tell Claude something at the start or the end of every session, the workflow isn't doing its job. So the rule became: **nobody keeps anything in their head, not me, not Claude. The structure keeps it.** Memory, human or AI, is unreliable. A queue, a skill or a checklist is not.

On every level:

| Level | What it means here |
|---|---|
| Me | One queue holds everything waiting on me, linked and capped, so I see it all in one place and never wonder what I missed. My learnings land in my own notes without my asking. |
| Claude | Anything repeated is a skill (how I explore data, how I grow code, closing a session, my debugging routine). Lessons are saved when they happen. Nothing lives only in chat: a promise or an open question goes in the hand-off note or the queue. |
| The harness | A feature goes in only if it takes something off someone's mind. Every list has a cap and a place where the overflow goes, so the lists themselves don't become the overwhelm. |

It stays alive through two checks. A short sweep at every session close asks: what did I have to remind Claude of, what is still only in chat, and is a list over its cap? A full audit at the end of every plan walks the whole workflow and asks, at each moment, "who has to remember something here?".

Together with KISS (the simplest thing that works), it's the base everything else stands on. It's still a working version, and it changes as I find new gaps.

## How it works

### Two repos (three, counting the project)

```
claude-harness/   (public, this repo)   HOW I work: rules, skills, hooks, templates, tools
brain/            (private)             WHAT each project knows: decisions, plans, baton, logs
my-project/       (any repo)            the code; its docs/ folder is a link into brain/my-project/docs
```

The project repo only ever sees code. Its `docs/` is a junction into the brain, so notes and decisions never end up
in the project's git history, but Claude finds them where it expects them.

See [`examples/brain/`](examples/brain/) for a small made-up brain with one project in it.

### The two rules everything else hangs on

1. **The harness is read-only for Claude.** It can propose a change (one line in chat, plus an entry in the
   brain's `_harness/inbox.md`). I read it, decide, and only then it gets edited. A permission rule enforces it.
2. **The brain is free rein.** Claude writes and commits there without asking. Git history is the safety net.

### A session, start to end

1. **Start-up hook**: once a day it tells me what's waiting on me (harness proposals, open questions).
2. **Baton**: Claude reads `docs/handoff.md`, a note under 25 lines: where we are, what's green, the one next
   thing to do, what not to touch.
3. **Plan** (`/harness:plan-step`, Opus, in plan mode): a short brief for me, then closed "cards" with calibrated
   time estimates. Anything undecided goes to my question list, not into a card.
4. **Build** (`/harness:build-card`, Opus / Sonnet): card by card, checks run, boxes ticked, real minutes logged.
5. **Retro** (`/harness:retro`) when a plan is done: real vs estimated time, and what we learned goes where it
   belongs (`/harness:learn`).
6. **Baton** (`/harness:baton`): overwrite the hand-off note, commit the brain. Next session picks it up from there.

### What's in here

**Rules**: [`CLAUDE.md`](CLAUDE.md). The working agreements and a plain-writing style. The installer imports it
into your global `~/.claude/CLAUDE.md`, so every project gets it.

**Skills** (`/harness:<name>`), 24 of them:

| Group | Skills |
|---|---|
| The loop | `plan-step`, `build-card`, `baton`, `retro`, `startup`, `close` (suggests ending a session, then runs the closing ritual), `grow` (one script first, move up a stage only when it gets messy) |
| Keeping it tidy | `learn` (route a lesson to the right place), `new-rule` (the check before any "always/never"), `doc-edits`, `commit`, `new-project` |
| Quality | `bug-hunt` (my debugging routine: Claude follows it, coaches me through it, or we hunt apart and compare notes), `visual-check` (look at the screen, not just the tests), `licence-check` (assets, code, datasets, model weights), `library-check` (a call's contract vs the installed version), `python-conventions`, `python-design-patterns`, `readable-code` (names, spacing and comments a reviewer reads once) |
| Data and ML / CV | `eda` (raw data first, one example before the loop, a claim is a finding only after its check ran), `ml-cv`: defaults for data, models, training and evaluation, for projects marked `Project type: ml-cv` |
| Writing | `written-for-humans` (reports, hand-overs, READMEs: name the reader first, inform instead of instruct) |
| Research and notes | `research-step` (literature research: find, pick five, compare, find the gaps), `dev-journal` (learnings into your own notes, in your own style) |

**Debugging like backpropagation.** `bug-hunt` is built on the analogy I find the most fitting. A neural network learns by backpropagation: it starts at the error in its output and passes it backwards, layer by layer, to find which part caused it. I debug the same way. I start at the wrong value, step one hop back to where it came from, and check it there. If it's still wrong, I step back again. The first hop where the value is right marks the spot: the bug sits between that hop and the next one. The alternative is guessing a cause, patching it and rerunning, which is guessing forwards, and that's where hours go.

**Hooks**: the daily start-up (open items, the Read count, anything due in the next 2 days), an activity stamp, and a guard that asks before risky commands (`git stash`,
`git add -A`, force pushes, `sed -i`) or before touching credentials.

**Tools** (standard library only): a code map, a file-length check, the estimate log and its calibration.

**Templates**: the baton, plan, decisions, owner questions and harness inbox files that new projects start from.

---

## Install

Needs **Windows** (for now: it uses `py` and `mklink /J` junctions), **Python 3.12+** and **Claude Code**.

**1. Clone this repo and make a brain.** The quickest start is copying [`examples/brain/`](examples/brain/)
somewhere private and making it a git repo. At minimum it needs `_harness/inbox.md` and `projects.toml`:

```toml
[myproject]
repo = "C:/path/to/myproject"
type = "ml-cv"   # optional: only for ML/CV projects
```

**2. Run the installer.** Safe to run again; `--dry-run` shows what it would change first.

```
py -3 tools/install.py --brain C:/path/to/brain
```

It writes `~/.claude/harness.toml`, imports the rules into `~/.claude/CLAUDE.md`, adds permissions to
`~/.claude/settings.json` (keeping a `.bak`), and links each project's `docs/` to its brain folder.

Optional: `--journal C:/path/to/notes` for `dev-journal`, plus a style guide in the brain at
`_owner/journal-style.md`.

**3. Add the plugin.** The installer prints two commands. In the terminal app, paste them into Claude Code:

```
/plugin marketplace add C:/path/to/claude-harness
/plugin install harness@claude-harness
```

In the VS Code extension there's no `/plugin` menu. Run the same steps with the extension's own `claude.exe`
(in `~/.vscode/extensions/anthropic.claude-code-<version>-win32-x64/resources/native-binary/`):
`claude.exe plugin marketplace add <path>`, then `claude.exe plugin install harness@claude-harness`.

Then open a new session. New project: `/harness:new-project`.

### Updating

Bump `plugin/.claude-plugin/plugin.json` with every change to `plugin/` (Claude Code caches the plugin by
version, so an unbumped change never arrives). Then `/plugin update` (or `claude.exe plugin update ...`).

Bigger changes (more than ~3 new files) arrive as a bundle in the brain's `_harness/staged/<version>/`. Read it,
then run its `apply.py` (`--dry-run` first). It only copies new files and never overwrites.

Tests: `py -3 -m pytest`.

---

## Where the ideas came from

- **Splitting the harness from the knowledge** (how I work vs what each project knows) is Protex AI's idea. They
  showed it at their Budapest meetup
  [*Harness Engineering, Safe Agents, and Computer Vision*](https://www.meetup.com/protex-ai-budapest/events/317268433/)
  (17 Nov 2026), and it's what got this repo started.
- **The rest, on top of and before that**, comes from Anthropic's own Claude Code docs and guidance, and from my
  own habits: how I plan, take notes and learn, and lots of trial and error with Claude.

---

## Status

A personal setup, shared as an example. It's opinionated and Windows-only, and it changes as I learn what works.
No licence: if you want to reuse a part of it, ask me.

`plugin/skills/python-design-patterns` is third-party, MIT, see its `SOURCE.md`.

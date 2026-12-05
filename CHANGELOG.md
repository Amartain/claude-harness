# Changelog

The plugin's version is in `plugin/.claude-plugin/plugin.json`. After a bump, run `/plugin update` in Claude Code.

## 0.4.3 · 2026-12-05

- New skill `socratic-mentor`: teach by questions. Inspired by and adapted from
  [socrates-skill](https://github.com/bevibing/socrates-skill) by RoundTable02 (MIT; source and licence in the
  skill's `SOURCE.md`). The owner's words set the help: `answer` (one rung: the source, then a concept hint, then
  the small answer), `lecture` (a university lecture), `baby steps` (intuition videos). Sources, offered with the
  question: the paper section, the function's docs page and its source lines at the installed version's tag.

## 0.4.2 · 2026-12-02

- `commit`: a README-only change also goes to `main` (matches the new line under "Work on `dev`" in CLAUDE.md).

## 0.4.1 · 2026-12-01

- NO FOMO, start-up hook: in the first session of the day it names the owner's queue (`queue` in harness.toml):
  open Read items (flagged over the cap of 30) and open items marked `(due DD-MM)` that are overdue or due within
  2 days. New `owner_queue.py` + tests. Part of the 0.4.0 NO FOMO work; its own version because the plugin cache
  only refreshes on a bump.
- `close` step 5 starts with a queue clean-up: every open item is checked against the session; done, overtaken or
  stale items are ticked, rewritten or removed.

## 0.4.0 · 2026-12-01

- New skill `bug-hunt`: the owner's debugging routine, modelled on backpropagation (start at the error in the
  output and pass it backwards, hop by hop, until the hop where the value is right; then real library source,
  then fresh eyes after two dead ends) in three modes: Follow, Coach, Co-worker (a sealed trace, then compare notes). Claude's
  own bugs escalate to the owner after two failed attempts. Lessons go to both the owner's notes and the brain.

- NO FOMO (working version): a Principles section in CLAUDE.md (KISS + NO FOMO, on three levels: owner, Claude,
  harness) and in the README. `close` opens with a NO FOMO sweep (reminders, chat-only items, list caps; old idea
  items become proposal notes). `retro` runs the full audit (`<brain>/_harness/no-fomo-audit.md`). The baton's
  first line is NEXT: the next job and a suggested model; the owner picks.

- New skill `eda`: raw data first, the owner's notebook style, one example before the loop, a claim is a finding
  only after its check ran, a summary with findings and number origins. `ml-cv` Data points to it.
- New skill `written-for-humans`: tone and structure for reports, hand-overs, READMEs and guides (not emails).
  Name the reader first, generated numbers apart from hand-written text, scale to the project.

## 0.3.9 · 2026-11-30

- `readable-code`: DataFrames get one name per state (`<what>_df`, a filter makes a new table, no name reassigned
  in a later notebook cell).

## 0.3.8 · 2026-11-30

- New skill `readable-code` (any language): names first, comments only where a name can't say it, a blank line
  per step, one thing per line. Constants bare under group headers; their origin goes in reports and docs.
  `python-conventions` points to it.

## 0.3.7 · 2026-11-30

- `ml-cv` Data: every number has an origin (measured, library default, or picked; picked ones listed to measure).
- `grow` At the start: how to review a stage-1 scope (smallest atomic version, the stage-1 model is the dummy).

## 0.3.6 · 2026-11-29

- `close` step 4: Done keeps only the current day; older Done items and finished harness inbox items move to
  weekly archive files named by ISO week, looked up by date and never read at start-up.
- CLAUDE.md (not the plugin): a turn that hands the owner something to review, decide or read puts it in the queue
  in that same turn.

## 0.3.5 · 2026-11-29

- New skill `grow`: projects grow in stages (one script, flat modules, a package, several packages) and move up
  one stage only when the current one gets messy or reuse needs it; each move is logged as a decision.
  `plan-step` runs it when a plan would add a file or a folder.
- New skill `close`: Claude raises a session close in one line (plan done, nothing left to act on, switching topic,
  long context); after the owner's yes it runs the ritual: lessons, retro, journal offer, queue tidy, project
  commit (ask), harness commit and plugin update, baton, ping cron off, one-table report.

## 0.3.4 · 2026-11-29

- README rewritten (what, why, goals, how, install, where the ideas came from) and a made-up example brain in
  `examples/brain/`.
- Model roles: Opus also builds creative or complex cards.
- Pings (hyperfocus guard): a ~20 min push-notification cron per session, and one push before any blocking call.
- `ml-cv`: video and sequences, compare each frame with its neighbour in the first data look; measure before
  stating a finding.
- The owner's queue (`queue` in `~/.claude/harness.toml`): read at start-up before asking anything; new owner items
  go there instead of into chat. `startup` handles it first. `install.py` keeps the `queue` key on a rerun (test).
- Harness commits at session end, once every harness change of the session is agreed.

## 0.3.3 · 2026-11-28

- `install.py --journal PATH` writes the `journal` key; a rerun keeps an existing one (it used to overwrite
  `harness.toml` and drop it). Tests added.
- `research-step`: check every link resolves before handing over a reading list; mark unchecked items (M).

## 0.3.2 · 2026-11-28

- Public harness holds generic direction only: owner-specific names (a model class, file names, note-naming scheme)
  removed from `ml-cv`, `research-step` and `dev-journal`; the details live in the brain's `_owner/` files.
- Rule: what the owner wants to learn goes to the owner's notes (`journal` in `~/.claude/harness.toml`), not the
  brain.

## 0.3.1 · 2026-11-27

- New skill `dev-journal`: writes learnings into the owner's dev journal (notes) in the owner's style, read
  from the brain's `_owner/journal-style.md`; offers a note at the end of a session that taught something; the
  journal folder is `journal` in `~/.claude/harness.toml`.

## 0.3.0 · 2026-11-27

From the ML/CV sweep (an earlier ML project's code and notes); every item walked with the owner.
- New skills (installed from the brain bundle with `apply.py`): `ml-cv` (gated by `Project type: ml-cv`),
  `python-conventions`, `library-check`, `research-step`.
- `licence-check` covers datasets, annotations and pretrained weights. `new-project` asks the project type, learning
  areas and, for ml-cv, the scope; the project template carries a `Project type:` line.
- `plan-step` and `build-card`: owner-builds cards for learning areas; GPU runs estimated with kind `experiment`,
  which `calibrate.py` keeps out of its `all` line.
- Rules: learning areas; a function table for explaining unfamiliar code; licences include datasets and weights;
  big harness changes arrive as a bundle.

## 0.2.0 · 2026-11-23

- New guard hook (`hooks/guard.py`): asks the owner before `git stash`, `git add -A` / `.`, force pushes, `sed -i`,
  `node -e` file writes, and anything touching `.ssh`, `.aws` or `.env`.
- `build-card` and `plan-step`: estimates carry a kind (app, ui, docs, tooling, harness) and are logged with
  `tools/log_estimate.py`, then calibrated with `tools/calibrate.py`.
- Rules: numbers a user would notice are proposals; unsure whether something is public-safe goes under "Ask me";
  bump the plugin version with each change to `plugin/`.

## 0.1.0 · 2026-11-23

- First release: global rules, 13 skills, templates, the start-up and activity hooks, the installer.

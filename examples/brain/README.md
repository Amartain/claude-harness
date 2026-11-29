# Example brain

A made-up brain with one made-up project (`weather-dashboard`), to show what a real one looks like after a few
sessions. Copy this folder somewhere private, `git init` it, and point the installer at it.

```
brain/
├── projects.toml              which project repos exist, and where (the installer links their docs/ here)
├── learnings.md               one line per lesson: what happened, the lesson, where it went
├── estimates.csv              every card: estimated vs real minutes (tools/calibrate.py reads it)
├── _harness/
│   └── inbox.md               harness changes Claude proposed; you decide at start-up
├── _owner/
│   └── journal-style.md       optional: how your notes look, for /harness:dev-journal
└── weather-dashboard/
    └── docs/                  the project repo sees this as its own docs/ (a junction)
        ├── CLAUDE.md          what's true for this project only
        ├── handoff.md         the baton: under 25 lines, overwritten every session
        ├── decisions.md       what you decided, with your words. Never re-asked
        ├── owner-queue.md     open questions, each with the default Claude uses meanwhile
        └── plans/
            └── step-01.md     a plan: brief for you, cards for the builder, "As built" after the retro
```

**What Claude reads when.** Every session: the baton. Before asking you anything: `decisions.md`. Before
building: the plan's card. Everything else only when the baton or the card points to it. That's what keeps a
session cheap.

**Why a separate repo?** The project's git only ever sees code. The brain can be messy, honest and private, and it
works for every project at once (`learnings.md`, `estimates.csv`, the inbox).

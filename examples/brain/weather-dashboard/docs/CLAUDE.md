# Weather dashboard

Project type: general

A one-page dashboard showing the next 48 hours of weather for one city, for people who check it on their phone in
the morning. What matters most: readable at a glance on a small screen.

The workflow comes from the harness (global CLAUDE.md). This file holds only what is true for this project.

## Docs

| File | Read before |
|---|---|
| `docs/handoff.md` | every session (the baton) |
| `docs/decisions.md` | asking the owner anything |
| `docs/owner-queue.md` | open owner questions only |
| `docs/plans/step-NN.md` | building that step |

## Project rules

- Temperatures in °C, one decimal at most. (owner: "nobody needs 21.37 degrees")

## Visual check axes

- Widths 390 px and 1440 px. Light and dark theme. Reduced motion on and off.

## Stack and commands

- Run: `npm run dev`
- All checks: `npm run check` (lint, types, tests)
- Tests only: `npm test`

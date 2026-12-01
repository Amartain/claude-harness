---
name: retro
description: Close a finished plan - fill its "As built" with real times, log the estimates, and route what was learned. Use when the last card of a plan is done.
---

# Close a plan

1. Fill the plan's **As built**: real minutes per card and in total, against the estimate. Say what surprised.
2. Every card has a row in `<brain>/estimates.csv` (`tools/log_estimate.py`); add the missing ones.
3. Ask: what went wrong, what was slow, what did the owner correct? Run `/harness:learn` on each answer.
4. **NO FOMO audit** (CLAUDE.md › Principles). Walk `<brain>/_harness/no-fomo-audit.md` row by row: each moment
   of the workflow (start, planning, building, close, reading, deadlines, between sessions), who has to remember
   something there, and the fix. Also ask: is there a process of the owner's with no skill yet? A rule nobody
   follows? Update the table; each new gap becomes a proposal. Run it too when a list hits its cap.
5. Close the count: "N lessons: X to the project, Y harness proposals in the inbox."
6. `/harness:baton`.

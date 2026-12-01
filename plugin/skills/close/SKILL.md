---
name: close
description: Close a session - route lessons, retro, queue tidy, commits, baton, stop the ping. Raise it in one line, then wait for the owner's yes, when the plan's cards are all done, nothing in the owner's queue is left for Claude to act on, the work is about to switch project or topic, or the context is getting long. Run it after that yes, or when the owner asks to close.
---

# Close a session

**Raising it.** One line, then wait: "Session could close: <the signal>. Close it?" Raise it once per signal.
The owner's yes starts the steps below. A no means keep working.

Skip a step that has nothing to do. Say which ones ran.

1. **NO FOMO sweep** (CLAUDE.md › Principles). Three questions; each answer is fixed now or proposed:
   - What did the owner have to remind me of? Propose a home for it.
   - What lives only in chat (a promise, a number, "later")? Into the baton, the queue or a note.
   - Is a list over its cap? Move the overflow to its drain. Default caps, unless the owner's style file says
     otherwise: queue Decide 5, Review 5, Read 30; harness inbox 10 open (group the rest into bundles).

   An idea item in the queue older than one session gets a proposal note, with its options worked out.
2. **Lessons.** Each mistake, surprise or owner correction not yet routed: `/harness:learn`. Lessons are routed
   when they happen; this step catches what's left.
3. **Plan finished:** `/harness:retro`.
4. **Journal.** The session taught the owner something reusable: offer `/harness:dev-journal` once.
5. **Owner's queue and harness inbox.** First a clean-up: read every open item against what this session did. An
   item that is done, overtaken by a later decision, or worded for a state that no longer holds is ticked,
   rewritten or removed, so the queue matches today. Finished items move to Done with the date. Done items from earlier days
   move, verbatim, to the week's archive file next to the queue, named by ISO week (`<queue name> archive
   2026-W48.md`, Monday to Sunday). Finished harness inbox items go the same way, to `<brain>/_harness/archive/
   <YYYY>-W<ww>.md`. The archives are looked up by date, never read at start-up. Anything new for the owner is
   added to the queue, including the baton's NEXT line as one item.
6. **Project repo.** Uncommitted work: name the files and ask. Commit only on a yes, through `/harness:commit`.
7. **Harness.** Edits the owner agreed to this session: run the harness tests, then one commit on `dev`. If
   `plugin/` changed, check the version bump, then update the installed plugin (the owner's machine file says how).
8. **Baton:** `/harness:baton`. It commits the brain.
9. **Ping.** Delete the session's ping cron (`CronList`, then `CronDelete`).
10. **Report.** One table: what was committed, where, at which hash. Then what is left, or "nothing waits".

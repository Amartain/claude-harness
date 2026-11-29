---
name: close
description: Close a session - route lessons, retro, queue tidy, commits, baton, stop the ping. Raise it in one line, then wait for the owner's yes, when the plan's cards are all done, nothing in the owner's queue is left for Claude to act on, the work is about to switch project or topic, or the context is getting long. Run it after that yes, or when the owner asks to close.
---

# Close a session

**Raising it.** One line, then wait: "Session could close: <the signal>. Close it?" Raise it once per signal.
The owner's yes starts the steps below. A no means keep working.

Skip a step that has nothing to do. Say which ones ran.

1. **Lessons.** Each mistake, surprise or owner correction from this session: `/harness:learn`.
2. **Plan finished:** `/harness:retro`.
3. **Journal.** The session taught the owner something reusable: offer `/harness:dev-journal` once.
4. **Owner's queue and harness inbox.** Finished items move to Done with the date. Done items from earlier days
   move, verbatim, to the week's archive file next to the queue, named by ISO week (`<queue name> archive
   2026-W48.md`, Monday to Sunday). Finished harness inbox items go the same way, to `<brain>/_harness/archive/
   <YYYY>-W<ww>.md`. The archives are looked up by date, never read at start-up. Anything new for the owner is
   added to the queue.
5. **Project repo.** Uncommitted work: name the files and ask. Commit only on a yes, through `/harness:commit`.
6. **Harness.** Edits the owner agreed to this session: run the harness tests, then one commit on `dev`. If
   `plugin/` changed, check the version bump, then update the installed plugin (the owner's machine file says how).
7. **Baton:** `/harness:baton`. It commits the brain.
8. **Ping.** Delete the session's ping cron (`CronList`, then `CronDelete`).
9. **Report.** One table: what was committed, where, at which hash. Then what is left, or "nothing waits".

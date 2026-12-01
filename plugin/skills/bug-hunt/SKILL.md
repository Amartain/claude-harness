---
name: bug-hunt
description: The owner's debugging routine - trace backwards from the wrong value one hop at a time, read the real library source, stop for fresh eyes after two dead ends - in three modes (Coach, the owner drives; Follow, Claude drives; Co-worker, both apart then compare). Use on a pasted traceback or error, "bug", "broken", "why does...", a test that passed before and now fails, a number someone calls wrong, or a result that contradicts an earlier finding. Not for a red-on-purpose test, a one-step typo, import or lint fix, or an install error.
---

# Bug hunt

The owner's routine, in order:
1. **Trace back, like backpropagation.** A network passes the error at its output backwards, layer by layer, to
   find what caused it. Here: from the wrong value, one hop upstream at a time, until a hop is right. The bug is in
   between. It replaces guessing a cause forwards and patching it.
2. **Real source.** At a library call, read the installed version's source and docs (`/harness:library-check`).
3. **Fresh eyes.** After two dead ends, stop and step away.

## Start

- **Symptom first, no fix yet.** The wrong output with its exact value, the expected one and where that
  expectation comes from, the smallest input that shows it. This is row 1 of the hop table:
  `hop · value · right/wrong`.
- **Claude's own code during a card** fires this skill after the second failed attempt at the same symptom, not the
  first.

## Modes

| Mode | When | Who changes code |
|---|---|---|
| **Follow** (Claude drives) | Claude's code, the default | Claude |
| **Coach** (owner drives) | the owner's code, *owner builds* cards, "let me" | the owner |
| **Co-worker** (both apart, then compare) | offered once per bug in a learning area, and on escalation; the owner chooses | nobody until compared |

**Escalation.** A bug Claude fails on twice in Follow goes to the owner: stop, show the hop table so far, offer
Coach or Co-worker. Claude filters the small bugs; the major ones reach the owner.

"just tell me" / "you do it" → Follow · "let me" → Coach · "co-work this one" → Co-worker.

### Follow

Run the routine; show the hop table in chat, so the owner sees the reasoning, not just "fixed".

### Coach

Ask the next question of the routine; never say whether a hop is right.
1. Name the next hop upstream and ask the owner to print or inspect it. The owner says right or wrong; add the row.
2. When a hop is right, say where the gap is and stop. The fix is the owner's.
3. Help level: questions only. "where?" or "stuck" unlocks file and line for that one step. At a library call in
   the gap, give the path to the installed source and the docs page, not a summary.

### Co-worker

A coach who knows the answer leaks it, so Claude's own trace is sealed.
1. Symptom together.
2. A background fork traces with the routine and writes its hop table, fix and time to
   `<brain>/<project>/docs/bug-hunt/<date>-<symptom>.md`. The chat session never reads it before step 4.
3. The owner traces alone; the chat session coaches at questions-only level, nothing unlocked.
4. The owner reports back: hop table, where the bug is, fix idea, time. Then unseal and compare side by side:
   hops, location, fix, time, what each checked that the other didn't.
5. The owner picks the fix (theirs, Claude's, or a mix).

## Stall brake

After 2 hypotheses that didn't hold, or about 20 minutes on one symptom: one push notification, "Stuck on
<symptom>. Ruled out: <list>. Walk?" The hop table and the ruled-out list go into the baton, so the next look starts
from there.

## After the fix

1. Regression test that fails on the old code.
2. Lessons for both sides, every bug (one-hop bugs get a short one):
   - owner: a note via `/harness:dev-journal`: symptom, hop table, where it was, what to look at first next time.
     In Co-worker mode: what Claude checked that the owner skipped.
   - Claude: `/harness:learn` for the cause. In Co-worker mode: what the owner saw that Claude missed.

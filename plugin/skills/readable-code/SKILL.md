---
name: readable-code
description: How code is named, spaced and commented so a human reviewer can read it once, top to bottom, without reverse-engineering it. Use when writing or reviewing code in any language.
---

# Readable code

Code is read far more often than it is written. Write for a reviewer who reads it once, top to bottom, and
should never have to reverse-engineer it. These are defaults: break one when the code reads better without it.

**Names first.** A sane name makes most comments unnecessary: `previous_kept`, not `prev`; `frame_index`, not
`idx`. Names that are standard in the field or library need no comment either (`num_epochs`, `lr`, `x, y, w, h`,
`bbox`, `logits`). Single letters only for short loops and well-known maths.

**DataFrames: one name per state.** Name each table by what its rows hold and what was filtered, with a `_df` suffix
(`scene_stats_df`, `no_noise_stats_df`), not bare `df`. A filter or transform makes a new named table instead of
reassigning the old one: earlier cells still rerun, any earlier state stays reachable, and two states can be
compared side by side (`describe()` before and after a filter). In a notebook, don't reassign a name in a later
cell; a one-off example gets a prefix (`example_grey`).

**Comments where the name can't say it.** A short comment above a multi-line step names the step
(`# forward pass`). A comment says *why* when the code can't (`# the previous epoch may end in .eval() mode`).
A variable gets a comment only when its name can't carry it: a unit, a shape, a convention (`# (B, 3, H, W)`,
`# (width, height), unlike numpy's (h, w)`). Constants sit in groups under a short header comment (`# MODEL SETUP`),
bare, as in standard code. Where a number came from (measured, library default, picked) belongs in the reports and
docs, not in a comment on every constant; a comment only where the value would surprise a reader of the field.
Skip comments that repeat the line.

**Spacing: one step, one paragraph.** Inside a function, a blank line ends each step (load, prepare, run,
save). Blank lines cost almost nothing; a reviewer's re-read costs a lot. Fewer lines is not a goal.

**One thing per line.** One assignment per line, except pairs that belong together (`x, y = point`). A
comprehension does one job; a nested or long one becomes a loop. A long call puts one argument per line.

## Example (Python; the same idea in any language)

Before:
```python
images, counts, prev, idx = [], Counter(), None, -1
while True:
    ok, frame = cap.read()
    if not ok:
        break
    idx += 1
    frame = crop_resize(frame)
    grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    if is_bad(grey):
        continue
```

After:
```python
images = []
counts = Counter()
previous_kept = None
frame_index = -1

while True:

    # read the next frame; read() fails at the end of the video
    ok, frame = cap.read()
    if not ok:
        break

    frame_index += 1

    # same size and colour space for every check below
    frame = crop_resize(frame)
    grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # drop black, white or blank frames
    if is_bad(grey):
        continue
```

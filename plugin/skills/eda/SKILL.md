---
name: eda
description: Explore a dataset before using it - tables, images, video, logs, text. Raw data first, one thing per cell, one example before the loop, a claim is a finding only after its check ran, a summary with findings and number origins. Use at the start of any data project, when new data arrives, or before a claim about the data goes into a report.
---

# Exploratory data analysis

Video, logs and text are data too: they get an EDA before any method is chosen for them.

## Steps

1. **Raw first.** Open 5-10 raw items before writing analysis code: rows, frames, files. Write down what surprised
   you. Questions for the analysis come from here, not from assumptions.
2. **Notebook layout.** Follow `<brain>/_owner/notebook-style.md` when it exists. Defaults otherwise: phase headers
   (Import · Cleaning · EDA · Summary), short noun-phrase topic headers, one thing per cell.
3. **Text after output belongs to the owner.** After each output, leave an empty markdown cell for the owner's
   prose. No "Finding:" stubs.
4. **Named states.** Each table is `<what>_df`. A filter or transform makes a new name; no name is reassigned in a
   later cell (`/harness:readable-code`).
5. **One example before the loop.** A per-item measurement first runs on one item, each step shown as an image or
   printed values. Then the loop over everything.
6. **A claim is a finding only after its check ran.** Until then it sits on a "To check" list in the notebook. An
   outlier rule follows the direction of the fault, so a real one-off event is not cut as noise.
7. **Summary at the end**, two tables:
   - findings: finding · cell · what it changes downstream
   - number origins: number · measured / library default / picked, and how · cell
8. **Hand-off.** The reasoning goes to a write-up for the owner (where: `<brain>/_owner/journal-style.md`). A
   notebook other people review has no private links.
9. **The owner's open notebook.** Before Claude edits it on disk, the owner saves it; after a re-run, the owner
   reloads before typing.

ML/CV projects: `/harness:ml-cv` › Data adds checks for video and sequences.

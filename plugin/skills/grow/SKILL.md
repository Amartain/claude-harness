---
name: grow
description: Grow a project in stages - one script first, then flat modules, a package, several packages - moving up only when the current stage gets messy or reuse needs it. Use at a project's start, and in plan-step when a plan would add a file or a folder.
---

# Grow in stages

KISS: the smallest stage that solves the problem adequately wins. If one script solves it, the project is done
growing.

| Stage | Shape |
|---|---|
| 1 | one script |
| 2 | several flat modules |
| 3 | a package with folders |
| 4 | several packages or services |

The repo shows the stage. Nothing records it, so nothing goes stale. `tests/` does not count.

## At the start

1. **Who writes the stage-1 script** depends on the project: the owner's learning goals, their skill level with
   it, and the timeline. Ask. Writing it is the owner's best way to find the project's shape. Seeing first what
   is possible can be the better call. An existing project gets its stage-1 scope written down instead of a script.
2. Either way, the stage-1 scope names one question the script answers, its input and its output.
   Reviewing a stage-1 scope: judge whether it is the smallest atomic version and picked the most important parts,
   not whether it spells out what the brief already fixes. The stage-1 model is the dummy on purpose: it does the
   work and becomes the baseline later stages must beat by enough.
3. One line in the decisions file: the rough estimate, "probably stage N, because ...". It is a guess, not a
   ceiling. The steps show the real stage.

## When a plan would add a file or a folder

1. Name the mess that the current stage can't hold:
   - the file is too long to hold in your head. A hint, not the rule: about 400 lines for a stage-1 Python
     script, set per language (verbose languages run longer). From stage 2 the hint is the project's file-length
     limit (`tools/check_file_length.py`). A stage-1 project raises that limit in `projects.toml`
     (`[<project>.file_length] limit`), or the check fails the one script early.
   - the same code is copy-pasted in two places (reuse)
   - changing one part keeps dragging an unrelated part along
   - a piece can't be tested without running everything
   - the current stage can't solve the problem at all
2. Mess alone is not enough: the next stage must make it clearly cleaner. Otherwise tidy up in place first.
3. No mess named: the plan keeps the current shape.
4. Move up one stage only. The plan's brief says so under "You'll see".
5. One line in the decisions file: `grew to stage N because <mess>`. If the rough estimate was wrong, say so there.

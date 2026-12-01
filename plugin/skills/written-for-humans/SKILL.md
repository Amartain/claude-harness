---
name: written-for-humans
description: Tone and structure for documents other people read - reports, hand-overs, READMEs, guides, conclusions, PR descriptions. Name the reader first, inform instead of instruct, keep generated numbers apart from hand-written guidance, scale to the project, reread as the recipient. Use before writing or revising any such document. Not for chat with the owner (CLAUDE.md covers that) or short emails (the owner drafts those elsewhere).
---

# Written for humans

Model text: `<brain>/_owner/writing-examples.md` when it exists. Read it first.

## Before writing

1. **Name the reader**: who they are, what they already know, what they do after reading. Show it to the owner in
   one line ("Written for: ..."), so a wrong guess is caught before the draft.

## Tone (every document)

2. **Inform, don't instruct.** State what the reader can't know: this data's quirks, the priorities, the context.
   Never explain an expert's basic job. Neutral and collegial.
3. **No taglines, no orders, no counts that might be wrong.** Name the thing instead ("the people at the pub corner",
   not "about four people").
4. **Markdown:** no hard line wraps. Bold only what a skimmer must catch. When the owner has bolded a text, keep
   exactly their bolds and add none.

## Structure (reports, READMEs, hand-overs, guides)

5. **Generated apart from written.** Numbers a script produces go in a generated file (for example `report.md`),
   rebuilt each run. Hand-written guidance doesn't repeat them, so it never goes stale.
6. **Shape by type.**
   - README: what it is · run order (every command run once, as written, before the commit) · layout as a table ·
     choices with their reasons · next steps
   - guide or hand-over: priorities and quirks, what is done and what is open
   - conclusion: one building paragraph, from result to meaning to next step
7. **Scale to the project.** A take-home gets a paragraph where a thesis gets a page.

## Before handing over

8. **Reread as the recipient.** Remove what they already know or would find patronising. Check each number against
   its source.

---
name: wf-plan-and-search
description: Workflow for a new or under-planned research question - writes the GPS plan, gathers the legal and historical context, and searches the planned record groups in parallel, with a gate after each stage. Use when questions/Q-<n>/plan.md is missing or must be rewritten.
argument-hint: <issue number>
---

# Workflow: plan and search

Agents (max 5): research-planner, context-historian, records-searcher

Input: issue number `<n>`; the research repo and branch `q/<n>-<slug>` from `start-issue`. Output: `plan.md`,
`context.md`, `sources/S-*.md`, `log.md`.

## Stages and gates

| # | Stage | Agent | Gate (must pass before the next stage) |
|---|---|---|---|
| 1 | Plan | `research-planner` | `plan.md` has objective, known facts, 2+ hypotheses (one null), jurisdictions, record groups in search order, FAN cluster, context needs, done-when |
| 2 | Context | `context-historian` (skip if the plan lists no context needs) | `context.md` has each law or custom cited and what it means for the evidence |
| 3 | Search | `records-searcher`, one per record group, at most three at once, free sources only | every search has a `log.md` entry with a Result, negatives included; each hit has a `sources/S-*.md` with a full citation |

## Run

1. Dispatch each agent with file paths and the issue number, never with your own conclusion. Tell each which era
   skill applies (`era-modern`, `era-early-modern`, `era-medieval`, `era-ancient`).
2. After stage 1, show the plan in chat and ask with `AskUserQuestion` (suggested answers plus Other) whether to
   change hypotheses or record groups before searching.
3. For a login-walled or JavaScript-heavy source, run the Muse check below (or `browser-retrieval` if the user prefers
   Claude's own browser pane); do not sign in, solve a CAPTCHA, or pay. For a paid order, interlibrary loan, or visit,
   log it `needs remote request` and draft a `record-retrieval` issue for the user to approve.
4. Run `python3 tools/pipeline_check.py . Q-<n> --through 2` in the research repo when the script exists, and include its output.

## Muse check (browser agent)

Muse is the user's own browser agent, not one of the workflow's agents. Use it when a needed record or image is behind
a login, a locked viewer, or a JavaScript-heavy page (Ancestry, FamilySearch images, Fold3, Newspapers.com, restricted
catalog items). Do not use it for what a plain search or fetch reaches, or for DNA pages.

When a stage finds such a record, stop and ask with `AskUserQuestion`:

- **Use Muse (Recommended):** you write the request; the user runs it.
- **I will fetch it myself:** the user supplies the image or text; continue from the file.
- **Skip it for now:** log the entry `needs remote request` and continue with what exists.
- Other (the user's own instruction).

If the user chooses Muse, follow skill `muse-prompt` Part A: pin the target from `plan.md`, `log.md`, and `sources/`;
name only deceased people; get the terms-of-service consent it requires and record `terms_risk_accepted: true`; fill
the template; save `questions/Q-<n>/muse/M-<k>.request.md`; run its linter. Then show the user:

1. the exact prompt to paste into Muse (print the file's contents in a code block),
2. where to put the reply: unzip it into `inbox/Q-<n>/M-<k>/` (that folder is not committed),
3. how to resume: run `/start-issue <n>` again.

Then set this workflow to **waiting** (hard stop; do other possible work first, but do not continue the stage that
needs the record). On resume, ingest the reply with `muse-prompt` Part B, check every transcription against its image,
and mark any source you could not check "Unverified Muse transcription". A Muse reading is a lead until the
`transcriber` has read the image itself. Never sign in, solve a CAPTCHA, or pay for the user.

## Gate report

Return: gates passed and failed, files written, searches done (count, negatives), leads not followed, and what could
not be reached and why. Search is **not exhaustive** if a planned record group is unsearched, only an index was seen
where an original exists, FAN members were not followed, or a parent or later jurisdiction was skipped; say which.

## Suggest next

- A record found only as an index or a login-walled image -> `wf-retrieve-record` (it will offer Muse).
- A Muse request is waiting -> stop; the user runs it, then `/start-issue <n>` resumes.
- Two or more people of the name in the hits -> `wf-same-name-identity`.
- DNA data supplied -> `wf-dna-evidence`.
- Search exhaustive -> `wf-analyze-and-prove`.
- Search blocked on remote requests -> stop, then `wf-document-and-publish` for what was done.

## Rules

No agent grades evidence here. Online trees are leads, not evidence. No living people or DNA identities in files. No
outward action without the user's yes. No AI attribution lines.

---
name: wf-retrieve-record
description: Workflow for a record-pull issue - finds and obtains one specific record (certificate, deed, register entry), transcribes it verbatim from the image, and audits its citation, with gates for the image, the transcription, and the citation. Use for issues labeled missing-record or remote-request.
argument-hint: <issue number>
---

# Workflow: retrieve a record

Agents (max 5): records-searcher, transcriber, citation-auditor

Input: issue number `<n>`. Output: `sources/S-*.md` with image, transcription, and citation; updated `log.md`.

## Stages and gates

| # | Stage | Agent | Gate |
|---|---|---|---|
| 0 | Target | you | Write a short `plan.md` if none exists: the exact record wanted, where it is held, the spelling variants and date range to try, and the issue's traps. Skip when `plan.md` exists |
| 1 | Obtain | `records-searcher`, then the Muse check below for any login-walled or JavaScript-heavy source | The image is in the repo (or a Muse request is waiting, or a `needs remote request` entry names the order, cost, and address), the general citation was logged before the look, and every search, including misses, is in `log.md` |
| 2 | Transcribe | `transcriber` (then a blind second `transcriber` for any reading the question depends on) | Verbatim transcription in the source file, uncertain readings marked, differences between the two readings resolved or listed |
| 3 | Audit | `citation-auditor` | `citation-audit.md` shows the citation complete (who, what, when, where-in, where-is, access date), the class correct, and each claim backed by a quoted line |

## Run

1. Stage 1 needs the file. If the image is already on the user's machine, ask with `AskUserQuestion`: "Where is the
   record image?" with suggested answers (a path in the repo, a Muse reply in `inbox/`, order a certified copy and
   stop) plus Other. If it must come from a login-walled or JavaScript-heavy site, run the Muse check below. Never
   sign in, pay, or solve a CAPTCHA.
2. Put images under `sources/<region>/` per the repo layout (check `CLAUDE.md` and `CONVENTIONS.md`; if the issue
   names another path, ask which to use). A Muse transcription is unverified until the transcriber reads the image.
3. Dispatch with file paths only. For stage 2 the blind reader must not see the existing transcription.
4. If the record turns out to name something that conflicts with the question (an age, a name, a parent), do not
   resolve it here; record it in the gate report.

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

Return: each gate pass, fail, or waiting; the source file path; the transcription's weakest readings; what the
record states against what the issue expected, including conflicts; and what could not be obtained.

## Suggest next

- Record in hand, transcribed, cited -> `wf-analyze-and-prove`.
- Record names a second man of the name, or a conflict of identity -> `wf-same-name-identity`.
- A Muse request is waiting -> stop; the user runs it, then `/start-issue <n>` resumes at ingest.
- Record needs a paid or in-person order -> stop; open a retrieval issue (draft only) and run `wf-document-and-publish`.
- Record is a negative result -> `wf-plan-and-search` for the next record group.

## Rules

Originals over indexes. Transcribe, do not interpret. No living people's details. No outward action without the
user's yes. No AI attribution lines.

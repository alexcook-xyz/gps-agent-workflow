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
| 1 | Obtain | `records-searcher` | The image is in the repo (or a `needs remote request` entry names the order, cost, and address), the general citation was logged before the look, and every search, including misses, is in `log.md` |
| 2 | Transcribe | `transcriber` (then a blind second `transcriber` for any reading the question depends on) | Verbatim transcription in the source file, uncertain readings marked, differences between the two readings resolved or listed |
| 3 | Audit | `citation-auditor` | `citation-audit.md` shows the citation complete (who, what, when, where-in, where-is, access date), the class correct, and each claim backed by a quoted line |

## Run

1. Stage 1 needs the file. If the image exists only on the user's machine or in a login-walled site, ask with
   `AskUserQuestion`: "Where is the record image?" with suggested answers (a path in the repo, a Muse reply in
   `inbox/`, order a certified copy and stop) plus Other. Never sign in, pay, or solve a CAPTCHA.
2. Put images under `sources/<region>/` per the repo layout (check `CLAUDE.md` and `CONVENTIONS.md`; if the issue
   names another path, ask which to use). A Muse transcription is unverified until the transcriber reads the image.
3. Dispatch with file paths only. For stage 2 the blind reader must not see the existing transcription.
4. If the record turns out to name something that conflicts with the question (an age, a name, a parent), do not
   resolve it here; record it in the gate report.

## Gate report

Return: each gate pass, fail, or waiting; the source file path; the transcription's weakest readings; what the
record states against what the issue expected, including conflicts; and what could not be obtained.

## Suggest next

- Record in hand, transcribed, cited -> `wf-analyze-and-prove`.
- Record names a second man of the name, or a conflict of identity -> `wf-same-name-identity`.
- Record needs a paid or in-person order -> stop; open a retrieval issue (draft only) and run `wf-document-and-publish`.
- Record is a negative result -> `wf-plan-and-search` for the next record group.

## Rules

Originals over indexes. Transcribe, do not interpret. No living people's details. No outward action without the
user's yes. No AI attribution lines.

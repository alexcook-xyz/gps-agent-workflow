---
name: wf-dna-evidence
description: Workflow for DNA evidence - interprets autosomal, Y-DNA, or mtDNA results against the documented hypotheses without exposing matches, folds them into the evidence analysis, and has them reviewed independently. Use when test results or match data bear on the question.
argument-hint: <issue number>
---

# Workflow: DNA evidence

Agents (max 5): dna-analyst, evidence-analyst, adversarial-reviewer

Input: issue number `<n>` and DNA data the user supplies as files or pasted tables kept outside the repo. Output:
`sources/S-*.md` of `type: dna` (no identities), an updated `analysis.md`, and `review.md` if anything is `proven`.

## Stages and gates

| # | Stage | Agent | Gate |
|---|---|---|---|
| 0 | Privacy | you | The data is outside the repo, and the user has said which matches may be summarized. Ask with `AskUserQuestion` if unclear |
| 1 | Interpret | `dna-analyst` | Source files list local match codes, cM, segments, and the documented line; every relationship each cM value allows is stated; no names, usernames, kit numbers, or contact details anywhere |
| 2 | Integrate | `evidence-analyst` | `analysis.md` says what the DNA supports, weakens, or cannot separate for each hypothesis, with the documentary evidence held as primary; endogamy flagged and confidence lowered |
| 3 | Review | `adversarial-reviewer` (file paths only; skip if nothing is `proven`) | `review.md` verdict pass, or the failures go back to stage 2 (three cycles at most, then downgrade to `probable`) |

## Run

Stop and report to the user, without concluding, for endogamy, half versus full relationships, an unexpected parent,
or adoption. Run `python3 tools/validate.py .` before the gate report.

## Gate report

Return: gates passed or failed, the clusters and what each supports, and any privacy hit. Never repeat a match's
identity in the report.

## Suggest next

`wf-analyze-and-prove` if the proof is still unwritten; `wf-document-and-publish` if it is written and reviewed;
`wf-same-name-identity` if DNA shows two lines under one name.

## Rules

DNA alone is never proof. Ethnicity estimates are not evidence for a person. Never contact matches. No outward
action without the user's yes. No AI attribution lines.

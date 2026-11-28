---
name: wf-analyze-and-prove
description: Workflow for turning gathered sources into a conclusion - classifies and correlates the evidence, resolves conflicts, writes the proof (or marks the question stalled and names the settling record), audits every citation, and has a fresh-context reviewer try to break any proven claim. Use when sources are in the repo and there is no proof.md yet.
argument-hint: <issue number>
---

# Workflow: analyze and prove

Agents (max 5): evidence-analyst, citation-auditor, adversarial-reviewer, context-historian (optional)

`context-historian` runs only when law or custom decides how a record is read.

Input: issue number `<n>` with `plan.md`, `log.md`, and sources. Output: `analysis.md`, `proof.md` (or `stalled`),
`citation-audit.md`, `review.md`.

## Stages and gates

| # | Stage | Agent | Gate |
|---|---|---|---|
| 0 | Ready? | you | `plan.md` exists, `log.md` shows every planned record group searched or a reason it cannot be, every image source cited has a transcription. If not, stop and suggest `wf-plan-and-search` or `wf-retrieve-record` |
| 1 | Analyze | `evidence-analyst` (reads `context.md`, `fan.md`, `land.md` if present) | `analysis.md` has the classification table, timeline, agreements, and `## Conflicts` with each conflict resolved or open, and an identity check |
| 2 | Prove | `evidence-analyst` | `proof.md` has a statement, summary, or argument (chosen by the evidence) with `conclusion_confidence`; or the question is `stalled` and the record that would settle it is named |
| 3 | Audit | `citation-auditor` | `citation-audit.md` has no incomplete citation and no claim without a quoted supporting line; failures return to stage 1 |
| 4 | Review | `adversarial-reviewer` (file paths only; skip if nothing is graded `proven`) | `review.md` verdict pass by a non-analyst; a fail returns to stage 1, three cycles at most, then downgrade to `probable` |

## Run

1. Never mark anything `proven` yourself; the analyst proposes it and the reviewer decides.
2. When a conflict is genuinely open, ask with `AskUserQuestion`: the suggested answers are keep as `possible`, search
   the named record (suggest the workflow), and Other.
3. Run `python3 tools/validate.py .` and `python3 tools/pipeline_check.py . Q-<n> --through 7` if they exist.

## Gate report

Return: the conclusion in one sentence with its grade, the proof form used, open conflicts, the reviewer's weakest
link, and the validator result.

## Suggest next

- Resolved or stalled -> `wf-document-and-publish`.
- Review failed twice on a search gap -> `wf-plan-and-search` for the named record group.
- Same-name doubt -> `wf-same-name-identity`.

## Rules

Judge the evidence, not the ancestors. Do not dismiss a discrepancy because it does not fit the family story. Do
not extend a line past the era skill's ceiling. No outward action without the user's yes. No AI attribution lines.

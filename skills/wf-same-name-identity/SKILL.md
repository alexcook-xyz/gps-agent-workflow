---
name: wf-same-name-identity
description: Workflow for same-name and missing-parentage problems - gathers context, builds the FAN cluster and identity profiles, plats land records, and reaches a graded identity conclusion, with a gate after each stage. Use when several people of one name share a place, or parentage or origin lacks direct evidence.
argument-hint: <issue number>
---

# Workflow: same-name identity

Agents (max 5): context-historian, fan-cluster-analyst, land-platter, evidence-analyst

Input: issue number `<n>` with sources already in `sources/` and a `log.md`. Output: `context.md`, `fan.md`,
`land.md`, an identity section in `analysis.md`, and updated person files.

## Stages and gates

| # | Stage | Agent | Gate |
|---|---|---|---|
| 1 | Context | `context-historian` | The laws and customs that separate or join people of this name (age, consent, guardianship, naming, Jr./Sr.) are cited in `context.md` |
| 2 | Cluster and land (parallel; skip land if there are no land records) | `fan-cluster-analyst`, `land-platter` | `fan.md` has a mentions table, an identity profile per man or woman, and an `Unassigned` list; `land.md` has closure and acreage with the script, and chains of title |
| 3 | Identity | `evidence-analyst` | `analysis.md` has an identity section: each hypothesis supported, weakened, or untested, each person file split or kept with a written argument, grades proposed (never `proven` from cluster evidence alone) |

## Run

1. Stage 2 needs transcriptions. If a land or court source has none, stop and suggest `wf-retrieve-record` first.
2. Ask with `AskUserQuestion` before splitting or merging person files: the suggested answers are the analyst's
   recommendation, keep separate until more evidence, and Other. Merges are never automatic.
3. Run `python3 tools/validate.py .` after person files change.

## Gate report

Return: gates passed or failed, the profiles found and which mentions are unassigned, the weakest identity split,
and the records that would test it (the associates' wills, estate files, deeds of gift, earlier residences).

## Suggest next

- Identity settled to `probable` or better -> `wf-analyze-and-prove`.
- Unassigned mentions or a weak split -> `wf-plan-and-search` for the named records.
- DNA could separate the lines -> `wf-dna-evidence`.

## Rules

Do not call a man the target because he is the only one found. Treat a shared neighborhood as a lead, not proof of
kinship. No online trees as evidence. No outward action without the user's yes. No AI attribution lines.

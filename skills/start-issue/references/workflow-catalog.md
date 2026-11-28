# Workflow catalog

Each workflow uses at most five agents. Pick by the issue's labels, its question, and what `questions/Q-<n>/` already holds.

| Workflow | Use when | Agents | Ends with | Then |
|---|---|---|---|---|
| `wf-plan-and-search` | New question, no `plan.md`, or the plan needs a rewrite after new evidence | research-planner, context-historian, records-searcher | plan, context notes, searched record groups, a log | `wf-retrieve-record` if a record must be fetched; `wf-same-name-identity` if several people share the name; else `wf-analyze-and-prove` |
| `wf-retrieve-record` | Issue label `missing-record` or `remote-request`; a specific record is wanted | records-searcher, transcriber, citation-auditor | the record in `sources/` with image, verbatim transcription, complete citation | `wf-analyze-and-prove` |
| `wf-same-name-identity` | Two or more people of one name in the area; parentage or origin lacks direct evidence | fan-cluster-analyst, land-platter, context-historian, evidence-analyst | identity profiles (`fan.md`, `land.md`, `context.md`) and a graded identity conclusion | `wf-analyze-and-prove` |
| `wf-dna-evidence` | DNA results bear on the question | dna-analyst, evidence-analyst, adversarial-reviewer | privacy-safe DNA source files and a graded finding | `wf-analyze-and-prove` or `wf-document-and-publish` |
| `wf-analyze-and-prove` | Sources are gathered and the question needs a conclusion | evidence-analyst, citation-auditor, adversarial-reviewer (+ context-historian when law or custom matters) | `analysis.md`, `proof.md` (or `stalled`), `citation-audit.md`, `review.md` | `wf-document-and-publish` |
| `wf-document-and-publish` | Always last; the question is resolved or stalled | report-writer, ethics-reviewer, repo-maintainer, repo-clerk | report, ethics pass, documented and tagged repo, drafted outward actions | follow-up issues, or done |
| `wf-repo-upkeep` | The issue is about the repository itself (docs, labels, templates, release) with no research question | repo-maintainer, repo-clerk | a clean audit and drafted outward actions | done |

## Muse (the user's browser agent)

Muse is not an agent in a workflow and does not count toward the limit of five. `wf-plan-and-search` and
`wf-retrieve-record` offer it whenever a record is behind a login or a JavaScript-heavy viewer: you write the linted
request (`muse-prompt`), the user runs it in Muse, unzips the reply into `inbox/Q-<n>/M-<k>/`, and runs
`/start-issue <n>` to resume at ingest.

## Choosing

1. No `plan.md` -> `wf-plan-and-search`, unless the issue is a single record pull (then `wf-retrieve-record`, which
   writes a short plan itself).
2. Issue says "retrieve", "pull", "certified copy", or has `missing-record` -> `wf-retrieve-record`.
3. A name appears for more than one person in the sources -> `wf-same-name-identity` before analysis.
4. DNA data or a DNA question -> `wf-dna-evidence`.
5. Sources exist and no `proof.md` -> `wf-analyze-and-prove`.
6. Proof or stall recorded -> `wf-document-and-publish`.
7. No research question in the issue -> `wf-repo-upkeep`.

## Suggesting the next workflow

After a gate report, use what the workflow found, not only the table: a search that surfaced two men of one name
suggests `wf-same-name-identity`; an analysis that failed review returns to `wf-analyze-and-prove`; a record that needs
a paid order suggests stopping, opening a retrieval issue, and running `wf-document-and-publish` on what was done.

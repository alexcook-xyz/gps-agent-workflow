# GPS standard crosswalk

The team's research standard is the Genealogical Proof Standard as set out in the BCG *Genealogy Standards*,
read through David E. Rencher, "The Genealogical Proof Standard (GPS) is Your Friend, not Your Enemy," BCG
Skillbuilding lecture W121, NGS Family History Conference, Grand Rapids, Michigan, 2018 (syllabus PDF,
https://www.ngsgenealogy.org/wp-content/uploads/2018/10/W121-Rencher-The-Genealogical-Proof-Standard-GPS-is-Your-Friend-2MAY18GrandRapidsNGS.pdf).

This page maps each point of that standard to the agent, file, and check that carries it out. It paraphrases the
lecture; read the original for its wording.

## The five elements

| GPS element (Rencher's plain name) | What it requires of the team | Agent | File | Check |
|---|---|---|---|---|
| A. Reasonably exhaustive search ("when is enough enough?") | A written plan; every record group searched or a reason it cannot be; originals over copies | `research-planner`, `records-searcher`, lead | `plan.md`, `log.md` | Pipeline gate 2; `adversarial-reviewer` element 1 |
| B. Complete, accurate citations ("bread crumbs back to the source") | Enough citation detail that another person can return to the exact item | `records-searcher`, `citation-auditor` | `sources/S-*.md`, `citation-audit.md` | Validator `## Citation`; citation audit |
| C. Analysis and correlation ("analyzing and testing the facts") | Each record read in its own time and place; no present-day frame; no reused solution untested | `context-historian`, `fan-cluster-analyst`, `land-platter`, `evidence-analyst` | `context.md`, `fan.md`, `land.md`, `analysis.md` | `adversarial-reviewer` element 3 |
| D. Resolution of conflicts ("checking for discrepancies") | No discrepancy dismissed because it does not fit belief; a family record is not preferred because it is "first-hand"; judge evidence, not ancestors | `evidence-analyst` | `analysis.md` `## Conflicts` | Pipeline gate 4; `adversarial-reviewer` element 4 |
| E. Soundly written conclusion ("crossing the finish line") | A written proof; a source or citation is not a proof; form chosen by the evidence | `evidence-analyst`, `report-writer` | `proof.md`, `report.md` | Pipeline gates 5 and 6 |

## Practices the standard adds

| Practice | Where it is enforced |
|---|---|
| Record the general citation elements before opening a record, and the specific elements after a hit, in the research log | `records-searcher` step 1; `research-log` |
| Have a research plan, not only an objective; order searches by record dependencies | `research-planner` steps 6 and 9 |
| Know the area's history and the laws of the time (for example, marriage age and parental consent), which can separate two people of the same name | `research-planner` context needs; `context-historian` |
| Use DNA beside the documentary record, not instead of it | `dna-analyst` |
| Make a full transcription, not an abstract, of a record type you do not yet know | `transcriber` step 3; `records-searcher` step 5 |
| Prefer originals over transcripts, copies, and secondary records | `records-searcher`; `citation-auditor` class check |
| Choose the proof form: statement (direct evidence, clear scope), summary (direct evidence, minor conflicts), argument (indirect evidence, significant conflicts, or same-name problems) | `evidence-analyst` step 3; `proof-argument`; `adversarial-reviewer` |
| Have the work read with fresh eyes for bias and missing evidence, as an editor would | `adversarial-reviewer` (fresh context, file paths only) |
| When the records cannot answer, document what was done, the hypothesis, and why the problem was put down | `stalled` status; `report-writer` section 9 |

## Grades

A conclusion is `proven` only when all five elements pass and `review.md` has `verdict: pass`. A conclusion may
be overturned by a new record; the grade and the files show how to re-test it.

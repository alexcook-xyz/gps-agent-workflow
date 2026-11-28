# Changelog

All notable changes are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Muse check in `wf-plan-and-search` and `wf-retrieve-record`: for a login-walled or JavaScript-heavy record the workflow asks whether to use Muse, writes the linted request with `muse-prompt`, stops at a waiting state, and resumes at ingest when the user returns with the reply. `start-issue` resumes a waiting request.
- `start-issue` skill: names the session `#<n> - <title>`, reads the issue, drafts a plan, asks with suggested answers, picks a workflow, runs it with gates, and suggests the next workflow after each.
- Seven gated workflows of at most five agents each: `wf-plan-and-search`, `wf-retrieve-record`, `wf-same-name-identity`, `wf-dna-evidence`, `wf-analyze-and-prove`, `wf-document-and-publish`, `wf-repo-upkeep`.
- `docs/usage.md`: step-by-step guide, an example run, outputs, rules, and troubleshooting.
- `scripts/check_workflows.py` (agent limit, agent existence, gate sections, catalog coverage) with a self-test and CI step; `install.sh` now also links the skills.

## [0.1.0] - 2026-11-28

### Added
- Fourteen Claude Code agents for research to the Genealogical Proof Standard: `research-planner`, `records-searcher`,
  `transcriber`, `context-historian`, `fan-cluster-analyst`, `land-platter`, `dna-analyst`, `evidence-analyst`,
  `citation-auditor`, `adversarial-reviewer`, `report-writer`, `ethics-reviewer`, `repo-maintainer`, and `repo-clerk`.
- `docs/workflow.md` (stages, agents, gates) and `docs/gps-standard-crosswalk.md` (GPS and Rencher 2018 mapped to
  agents and checks).
- `scripts/check_agents.py` with a self-test, a CI workflow, and `install.sh`.

# GPS Agent Workflow

A team of Claude Code subagents that carries out genealogical research to the **Genealogical Proof Standard (GPS)**:
planning, record searching, transcription, context, cluster and land analysis, evidence analysis, citation audit,
adversarial review, reporting, an ethics gate, and repository upkeep. Each agent has one job, a model and effort chosen
for that job, and a list of the only files it may write.

**Status:** active. Agents are stable; their prompts change through reviewed pull requests.

## Contents

- [Why](#why)
- [The team](#the-team)
- [Workflow](#workflow)
- [Standards](#standards)
- [Install](#install)
- [Use](#use)
- [Repository layout](#repository-layout)
- [Contribute](#contribute)
- [Cite](#cite)
- [License](#license)

## Why

A single assistant that plans, searches, reasons, and judges its own work will agree with itself. The GPS asks for a
reasonably exhaustive search, complete citations, sound analysis, resolved conflicts, and a written conclusion. This
team splits those duties so that no agent grades its own work, reviewers never see the analyst's reasoning, and
nothing leaves the workspace before a privacy and ethics check.

## The team

| Agent | Model / effort | Job | Writes only |
|---|---|---|---|
| `research-planner` | opus / high | Research plan: hypotheses, locality and record survey, search order by dependency, context needs | `plan.md` |
| `records-searcher` | sonnet / medium | Search one record group; cite before looking; log every search, including negatives | `sources/S-*.md`, `log.md` |
| `transcriber` | opus / high | Verbatim transcription, abstract, translation; blind second reader | source transcriptions |
| `context-historian` | opus / high | Laws, record practice, local history, and customs of the time and place | `context.md` |
| `fan-cluster-analyst` | opus / high | Separate same-name people; FAN cluster and associates matrix | `fan.md` |
| `land-platter` | opus / high | Plat metes and bounds; closure, acreage, chain of title | `land.md`, plats |
| `dna-analyst` | sonnet / medium | DNA evidence without exposing matches | DNA source files |
| `evidence-analyst` | opus / high | Classify evidence, resolve conflicts, grade, write the proof | `analysis.md`, `proof.md`, `people/` |
| `citation-auditor` | sonnet / high | Citations complete; each claim's source supports it | `citation-audit.md` |
| `adversarial-reviewer` | opus / xhigh, fresh context | Try to break a `proven` claim against all five GPS elements | `review.md` |
| `report-writer` | opus / high | Final report with footnotes and NGSQ numbering; documented stops | `report.md` |
| `ethics-reviewer` | sonnet / high | Privacy, DNA, rights, and overstatement gate before any push | `ethics-review.md` |
| `repo-maintainer` | sonnet / medium | Document and maintain the GitHub repos; drafts every outward action | docs and community files |
| `repo-clerk` | haiku / low | Mechanical validator and formatting fixes | as directed |

## Workflows

Start from an issue: `/start-issue <n>`. It picks one of seven gated workflows, each using at most five agents, and
suggests the next after every gate report. See [docs/workflow.md](docs/workflow.md).

Across all workflows, one question moves through these stages:

```
issue ─► research-planner ─► records-searcher ×N (+ dna-analyst) ─► transcriber
      ─► context-historian │ fan-cluster-analyst │ land-platter   (parallel, as the plan needs)
      ─► evidence-analyst ─► citation-auditor ─► adversarial-reviewer (if proven)
      ─► validator + repo-clerk ─► report-writer ─► ethics-reviewer ─► PR ─► repo-maintainer
```

A failed review returns to the evidence analyst (three cycles at most, then the grade drops to `probable`). A question
the records cannot answer is closed as `stalled`, with what was done, the hypothesis, and the record that would settle
it. Stage detail: [docs/workflow.md](docs/workflow.md).

## Standards

- Genealogical Proof Standard and BCG *Genealogy Standards* (documenting, researching, writing)
- David E. Rencher, "The Genealogical Proof Standard (GPS) is Your Friend, not Your Enemy" (NGS 2018), adopted as the
  team's working reading of the GPS: see the [crosswalk](docs/gps-standard-crosswalk.md)
- Elizabeth Shown Mills, *Evidence Explained*, for citations and evidence classes
- BCG Code of Ethics and the Genetic Genealogy Standards, for privacy and DNA

## Install

Requirements: [Claude Code](https://claude.com/claude-code), and the skills the agents load, from
[genealogy-agent-skills](https://github.com/alexcook-xyz/genealogy-agent-skills) (install that first).

```bash
git clone https://github.com/alexcook-xyz/gps-agent-workflow.git
cd gps-agent-workflow
./install.sh            # links agents and workflow skills into ~/.claude; --dry-run to preview, --uninstall to remove
```

Start a new Claude Code session afterwards. Existing agent files with the same name are never overwritten.

## Use

1. Check out the issue's branch in your research repository: `git checkout q/<n>-<slug>`.
2. Start Claude Code there and run `/start-issue` (or `/start-issue <n>`).
3. Paste the `/rename #<n> - <title>` line it prints, read the plan, and answer its questions (suggested answers, or Other).
4. Run the workflow it recommends. When a record is behind a login, it offers to write a Muse prompt for you to run in
   your browser agent; you return the reply and run `/start-issue` again to resume. After each one you get a gate report and a suggested next workflow.
5. `wf-document-and-publish` runs last: report, privacy and ethics check, documentation, then your yes or no on each push,
   pull request, comment, label, close, and follow-up issue. Nothing is merged for you.

Full guide with an example and troubleshooting: [docs/usage.md](docs/usage.md). Which workflow fits which issue:
[workflow catalog](skills/start-issue/references/workflow-catalog.md).

You can also dispatch a single agent: "Use the context-historian on Q-12: what did Kentucky law require for a groom
under 21 to marry in 1934?"

## Repository layout

```
agents/                one Markdown file per agent (frontmatter: name, description, model, effort, tools, skills)
skills/                start-issue and the wf-* workflows (each: agents used, stages and gates, next steps)
docs/                  usage guide, workflow stages, standards crosswalk
scripts/check_agents.py     agent frontmatter and skill-reference checks (standard library; --self-test)
scripts/check_workflows.py  workflow checks: five-agent limit, gates, catalog (--self-test)
install.sh             user-level installer
```

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). One concern per pull request; Conventional Commits; the checks must pass.

## Cite

See [CITATION.cff](CITATION.cff).

## License

[MIT](LICENSE)

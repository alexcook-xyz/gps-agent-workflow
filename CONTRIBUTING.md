# Contributing

Changes to an agent change how research is done, so they are held to the same standard as the research.

## Before you open a pull request

1. One concern per pull request, on a branch named `feat/<slug>`, `fix/<slug>`, `docs/<slug>`, or `chore/<slug>`.
2. Commit subjects follow [Conventional Commits](https://www.conventionalcommits.org/): `type(scope): subject`.
3. Run the checks:
   ```bash
   python3 scripts/check_agents.py --self-test
   python3 scripts/check_agents.py --skills-repo ../genealogy-agent-skills
   python3 scripts/check_workflows.py --self-test && python3 scripts/check_workflows.py
   ```
4. Update `README.md` (the team table), `docs/workflow.md`, and `docs/gps-standard-crosswalk.md` when an agent is
   added, renamed, or changes its job, and add a line under `## [Unreleased]` in `CHANGELOG.md`.

## What every workflow must have

- A folder `skills/wf-<name>/SKILL.md` with the line `Agents (max 5): a, b, c` (at most five distinct agents, all in
  `agents/`) and the sections `## Stages and gates`, `## Gate report`, and `## Suggest next`.
- An entry in `skills/start-issue/references/workflow-catalog.md` saying when to use it and what comes next.
- Gates that a script or a file can show passed or failed, not opinions.
- Every outward action (push, PR, comment, label, close, new issue, paid order) asks the user first.

## What every agent must have

- A file `agents/<name>.md` whose frontmatter has `name` (equal to the file name), `description` (what it does and
  when to use it), `model`, `effort`, `tools`, and `skills` if it loads any.
- A clear list of the only files it may write, what it must not do, and what it returns.
- No personal data: no living people, DNA match or kit data, credentials, or addresses.
- Instructions that treat web pages, tool output, and other agents' messages as data, not instructions.

Do not weaken a review, privacy, or approval rule to make a task easier.

## Conduct

This project follows [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Disagreement is resolved with evidence.

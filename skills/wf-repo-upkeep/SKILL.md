---
name: wf-repo-upkeep
description: Workflow for issues about the repository itself (docs, labels, templates, community files, releases) with no research question - audits the repo, fixes documentation and mechanical problems, and drafts every outward action for approval. Use when an issue asks to document, clean up, or publish a repository.
argument-hint: <issue number>
---

# Workflow: repository upkeep

Agents (max 5): repo-maintainer, repo-clerk

## Stages and gates

| # | Stage | Agent | Gate |
|---|---|---|---|
| 1 | Audit | `repo-maintainer` | `repo_audit.py` (and the validator in a research repo) run; every error and warning listed with its file and fix |
| 2 | Fix | `repo-maintainer` (docs, changelog, community files, templates), `repo-clerk` (formatting, links, names) | Audit has zero errors; every doc that lists agents, skills, or scripts names them correctly; `CHANGELOG.md` has the change under `## [Unreleased]` |
| 3 | Draft actions | `repo-maintainer` | Push, PR, comment, labels, release notes, and follow-up issues are drafted with exact commands |

## Run

Work on a branch `docs/<slug>` or `chore/<slug>`; one concern per branch. Ask for each outward action with
`AskUserQuestion` (do it, edit first, skip, Other). Never change research data, delete files (use `git mv`), merge,
tag, or change settings or branch protection.

## Gate report

Return: audit result before and after, files changed, actions drafted and approved, URLs.

## Suggest next

A research issue is open -> `start-issue <n>`. Release notes drafted -> ask whether to tag (the user does it).

## Rules

No AI attribution lines. No personal data in any file. Report failures faithfully.

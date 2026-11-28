# How to use the workflows

This guide takes you from a GitHub issue to a documented, reviewed answer. Time to first run: about ten minutes.

## Before you start

1. Install [Claude Code](https://claude.com/claude-code) and the [GitHub CLI](https://cli.github.com/) (`gh auth login`).
2. Install the skills the agents load, then this repo's agents and workflows:

   ```bash
   git clone https://github.com/alexcook-xyz/genealogy-agent-skills.git && ./genealogy-agent-skills/install.sh
   git clone https://github.com/alexcook-xyz/gps-agent-workflow.git && ./gps-agent-workflow/install.sh
   ```

   On Windows, run these in Git Bash. The installer links where it can and otherwise copies; after a `git pull`, remove
   the old copies in `~/.claude/agents` and `~/.claude/skills` and run `install.sh` again.
3. Have a research repository set up with the `research-repo-init` skill, with its issues on GitHub. Keep it private if it
   names any living person.
4. Start a **new** Claude Code session after installing so the agents and skills load.

## Run an issue

1. Check out the issue's branch in your research repository: `git checkout q/<n>-<slug>`.
2. Start Claude Code in that folder and run:

   ```
   /start-issue
   ```

   or `/start-issue 12` to name the issue. With no number, it reads the number from the branch name.
3. **Rename the session** when it asks you to. It prints a line such as `/rename #12 - [Record Pull]: Marriage record ...`;
   paste it. (If your Claude Code can rename the session itself, it does.)
4. **Read the plan** it writes in chat. Nothing is edited yet. It states the objective, what the issue's acceptance
   criteria need, what is already in the repo, and which workflow it recommends and why.
5. **Answer the questions.** Each has suggested answers with the best one marked "Recommended", and "Other" lets you type
   your own. Typical questions: which workflow first, where a record image is, whether a paid copy is approved.
6. **Watch the gates.** A workflow runs its stages in order and stops at a failed gate. After each workflow you get a gate
   report (pass, fail, or waiting; the files written) and a suggested next workflow. You choose: run it, run another, or
   stop.
7. **Finish with `wf-document-and-publish`.** It always runs last, even for a stalled issue. It writes the report, runs
   the privacy and ethics check, and brings the repo's documentation up to standard. Then it asks you, one action at a
   time, whether to push, open the pull request, comment on the issue, apply labels, close or keep the issue open, create
   follow-up issues, and draft release notes. It never merges and never tags.

## Getting documents with Muse

When a record is behind a login or a JavaScript-heavy viewer (Ancestry, FamilySearch images, Fold3, Newspapers.com),
the workflow stops and asks: **Use Muse**, fetch it yourself, or skip it for now. If you choose Muse:

1. Claude writes a request (`questions/Q-<n>/muse/M-<k>.request.md`), lints it, and asks you to accept the sites'
   terms-of-service risk where that applies. It names only deceased people.
2. Copy the prompt it shows into Muse and run it in your own logged-in browser.
3. Unzip Muse's reply into `inbox/Q-<n>/M-<k>/` (this folder is never committed).
4. Run `/start-issue <n>` again. It ingests the reply, checks each transcription against its image, and continues.

A Muse reading is a lead until the `transcriber` agent has read the image itself. Muse does not count toward a
workflow's five agents.

## Which workflow runs when

| Your issue | Workflow it starts with | Then usually |
|---|---|---|
| A question with no plan yet | `wf-plan-and-search` | `wf-retrieve-record`, `wf-same-name-identity`, or `wf-analyze-and-prove` |
| A record to pull (`missing-record`) | `wf-retrieve-record` | `wf-analyze-and-prove` |
| Several people of one name, or no direct evidence of parentage | `wf-same-name-identity` | `wf-analyze-and-prove` |
| DNA results | `wf-dna-evidence` | `wf-analyze-and-prove` |
| Sources gathered, conclusion needed | `wf-analyze-and-prove` | `wf-document-and-publish` |
| The repository itself (docs, labels, release) | `wf-repo-upkeep` | done |

You can call any workflow directly in the same session, for example `/wf-retrieve-record 1`, but `/start-issue` is the
normal entry because it reads the issue and records each gate.

## Example: a record-pull issue

```
git checkout q/1-russell-cook-sneed-marriage
claude
> /start-issue
  Issue #1: marriage record pull. Recommended workflow: wf-retrieve-record.
  Q: Where is the 1934 certificate image?  [In the repo] [A Muse reply in inbox/] [Order a certified copy and stop] [Other]
> wf-retrieve-record: gate 1 pass (image in repo), gate 2 pass (blind second read agrees), gate 3 pass (citation complete)
  Next: wf-analyze-and-prove?  [Run it (Recommended)] [Run a different workflow] [Stop here]
> ... wf-document-and-publish: ethics pass; push? PR? comment? labels? follow-up issues?
```

## What you will find afterwards

For a question `Q-<n>` in the research repo:

```
questions/Q-<n>/plan.md              the plan             (research-planner)
questions/Q-<n>/log.md               every search         (records-searcher)
questions/Q-<n>/context.md           law and custom       (context-historian)
questions/Q-<n>/fan.md, land.md      identity, land       (fan-cluster-analyst, land-platter)
questions/Q-<n>/analysis.md          the evidence         (evidence-analyst)
questions/Q-<n>/proof.md             the proof or the stall
questions/Q-<n>/citation-audit.md    citation check       (citation-auditor)
questions/Q-<n>/review.md            independent review   (adversarial-reviewer)
questions/Q-<n>/report.md            the finished report  (report-writer)
questions/Q-<n>/ethics-review.md     privacy gate         (ethics-reviewer)
questions/Q-<n>/pipeline.md          workflow log: which workflow ran, when, with what result
sources/S-*.md, people/P-*.md        sources with citations; people with graded facts
```

## Rules the workflows keep

- At most five agents per workflow. A sixth need means another workflow, which you are asked about.
- You approve every outward action: push, pull request, comment, label, close, new issue, paid order. Nothing is merged.
- Reviewers read files only, never the analyst's reasoning.
- Online trees and AI output are leads, not evidence. No living people's details or DNA match identities enter the repo.
- A source that needs a login, CAPTCHA, payment, or visit is handed to you with the exact item to do.
- Commits, pull requests, and comments carry no AI attribution unless your repository's rules say otherwise.

## When something goes wrong

| Symptom | Fix |
|---|---|
| `/start-issue` is not found | Run `install.sh` and start a new session |
| "uninitialized" or "skills-repo" | Run it from a research repo set up with `research-repo-init`, not from the skills repo |
| A gate fails | Read its detail line; the workflow's first suggestion is to fix that gate |
| Review fails three times | The grade drops to `probable`; the report records why |
| You want to stop midway | Choose "Stop here"; `pipeline.md` records where you were. Run `/start-issue` again to resume |

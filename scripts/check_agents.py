#!/usr/bin/env python3
"""Check every agent file: frontmatter keys, name equals file name, valid model and effort, and (optionally)
that every skill it loads exists in a skills repository.

    python3 scripts/check_agents.py [--skills-repo PATH] [--self-test]
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

MODELS = {"opus", "sonnet", "haiku", "inherit"}
EFFORTS = {"low", "medium", "high", "xhigh", "max"}
REQUIRED = ("name", "description", "model", "effort", "tools")


def frontmatter(text: str) -> tuple[dict[str, str], list[str]] | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fm: dict[str, str] = {}
    skills: list[str] = []
    in_skills = False
    for line in lines[1:]:
        if line.strip() == "---":
            return fm, skills
        if in_skills and line.startswith("  - "):
            skills.append(line[4:].strip())
            continue
        in_skills = False
        if ":" in line and not line.startswith(" "):
            key, _, value = line.partition(":")
            fm[key.strip()] = value.strip()
            in_skills = key.strip() == "skills" and not value.strip()
    return None


def check(agents_dir: Path, skills_repo: Path | None) -> list[str]:
    problems: list[str] = []
    files = sorted(p for p in agents_dir.glob("*.md") if p.name != "README.md")
    if not files:
        problems.append(f"{agents_dir}: no agent files")
    for p in files:
        parsed = frontmatter(p.read_text(encoding="utf-8"))
        if parsed is None:
            problems.append(f"{p.name}: no frontmatter")
            continue
        fm, skills = parsed
        for key in REQUIRED:
            if not fm.get(key):
                problems.append(f"{p.name}: missing '{key}'")
        if fm.get("name") and fm["name"] != p.stem:
            problems.append(f"{p.name}: name '{fm['name']}' != file name '{p.stem}'")
        if fm.get("model") and fm["model"] not in MODELS:
            problems.append(f"{p.name}: model '{fm['model']}' not in {sorted(MODELS)}")
        if fm.get("effort") and fm["effort"] not in EFFORTS:
            problems.append(f"{p.name}: effort '{fm['effort']}' not in {sorted(EFFORTS)}")
        if skills_repo is not None:
            for s in skills:
                if not (skills_repo / "skills" / s / "SKILL.md").is_file():
                    problems.append(f"{p.name}: skill '{s}' not found in {skills_repo}")
    return problems


GOOD = """---
name: good-agent
description: Does one job.
model: sonnet
effort: medium
tools: Read
skills:
  - real-skill
---
Body.
"""


def self_test() -> int:
    failures: list[str] = []

    def expect(label: str, cond: bool) -> None:
        print(("  ok   " if cond else "  FAIL ") + label)
        if not cond:
            failures.append(label)

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        agents = root / "agents"
        agents.mkdir()
        (root / "skills" / "real-skill").mkdir(parents=True)
        (root / "skills" / "real-skill" / "SKILL.md").write_text("x", encoding="utf-8")
        (agents / "good-agent.md").write_text(GOOD, encoding="utf-8")
        expect("good agent passes", check(agents, root) == [])

        (agents / "bad-name.md").write_text(GOOD, encoding="utf-8")
        expect("name must equal file name", any("!= file name" in x for x in check(agents, root)))
        (agents / "bad-name.md").unlink()

        (agents / "bad-model.md").write_text(GOOD.replace("good-agent", "bad-model").replace("sonnet", "gpt"), encoding="utf-8")
        expect("unknown model is rejected", any("model 'gpt'" in x for x in check(agents, root)))
        (agents / "bad-model.md").unlink()

        (agents / "no-tools.md").write_text(GOOD.replace("good-agent", "no-tools").replace("tools: Read\n", ""), encoding="utf-8")
        expect("missing tools is rejected", any("missing 'tools'" in x for x in check(agents, root)))
        (agents / "no-tools.md").unlink()

        (agents / "ghost.md").write_text(GOOD.replace("good-agent", "ghost").replace("real-skill", "ghost-skill"), encoding="utf-8")
        expect("missing skill is reported", any("ghost-skill" in x for x in check(agents, root)))
        expect("skill check is skipped without a skills repo", check(agents, None) == [])

    print("PASS" if not failures else f"FAILED: {failures}")
    return 0 if not failures else 1


def main(argv: list[str]) -> int:
    if "--self-test" in argv:
        return self_test()
    skills_repo = None
    if "--skills-repo" in argv:
        skills_repo = Path(argv[argv.index("--skills-repo") + 1]).resolve()
    root = Path(__file__).resolve().parent.parent
    problems = check(root / "agents", skills_repo)
    for line in problems:
        print("ERROR", line)
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

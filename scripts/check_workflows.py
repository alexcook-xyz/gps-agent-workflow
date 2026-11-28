#!/usr/bin/env python3
"""Check every workflow skill (skills/wf-*/SKILL.md) and the start-issue skill.

A workflow must: have frontmatter whose name equals its folder; list its agents on a line
`Agents (max 5): a, b, c` using at most five distinct agents that exist in agents/; and contain the sections
`## Stages and gates`, `## Gate report`, and `## Suggest next`. start-issue must name every workflow in its catalog.

    python3 scripts/check_workflows.py [--self-test]
"""
from __future__ import annotations

import re
import sys
import tempfile
from pathlib import Path

MAX_AGENTS = 5
SECTIONS = ("## Stages and gates", "## Gate report", "## Suggest next")
AGENTS_RE = re.compile(r"^Agents \(max 5\):\s*(.+)$", re.M)


def agent_names(agents_dir: Path) -> set[str]:
    return {p.stem for p in agents_dir.glob("*.md") if p.name != "README.md"}


def frontmatter(text: str) -> dict[str, str] | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fm: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fm
        if ":" in line and not line.startswith(" "):
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip()
    return None


def listed_agents(text: str) -> list[str]:
    m = AGENTS_RE.search(text)
    if not m:
        return []
    out = []
    for part in m.group(1).split(","):
        name = re.sub(r"\(.*?\)", "", part).strip().strip("`").strip()
        if name:
            out.append(name)
    return out


def check(root: Path) -> list[str]:
    problems: list[str] = []
    agents = agent_names(root / "agents")
    skills = root / "skills"
    wfs = sorted(d for d in skills.glob("wf-*") if d.is_dir())
    if not wfs:
        problems.append("skills: no wf-* workflows")
    for d in wfs:
        f = d / "SKILL.md"
        if not f.is_file():
            problems.append(f"{d.name}: no SKILL.md")
            continue
        text = f.read_text(encoding="utf-8")
        fm = frontmatter(text)
        if fm is None:
            problems.append(f"{d.name}: no frontmatter")
            continue
        if fm.get("name") != d.name:
            problems.append(f"{d.name}: name '{fm.get('name')}' != folder")
        if not fm.get("description"):
            problems.append(f"{d.name}: no description")
        names = listed_agents(text)
        if not names:
            problems.append(f"{d.name}: no 'Agents (max 5): ...' line")
        if len(set(names)) > MAX_AGENTS:
            problems.append(f"{d.name}: {len(set(names))} agents; the limit is {MAX_AGENTS}")
        for n in names:
            if n not in agents:
                problems.append(f"{d.name}: agent '{n}' not found in agents/")
        for s in SECTIONS:
            if s not in text:
                problems.append(f"{d.name}: missing section '{s}'")
    start = skills / "start-issue" / "SKILL.md"
    cat = skills / "start-issue" / "references" / "workflow-catalog.md"
    if not start.is_file():
        problems.append("start-issue: no SKILL.md")
    if not cat.is_file():
        problems.append("start-issue: no references/workflow-catalog.md")
    else:
        ctext = cat.read_text(encoding="utf-8")
        for d in wfs:
            if f"`{d.name}`" not in ctext:
                problems.append(f"workflow-catalog.md: does not list {d.name}")
    return problems


def _wf(name: str, agents: str, sections: bool = True) -> str:
    body = f"---\nname: {name}\ndescription: Does a thing.\n---\n# W\nAgents (max 5): {agents}\n"
    if sections:
        body += "## Stages and gates\n## Gate report\n## Suggest next\n"
    return body


def self_test() -> int:
    failures: list[str] = []

    def expect(label: str, cond: bool) -> None:
        print(("  ok   " if cond else "  FAIL ") + label)
        if not cond:
            failures.append(label)

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "agents").mkdir()
        for a in ("a1", "a2", "a3", "a4", "a5", "a6"):
            (root / "agents" / f"{a}.md").write_text("x", encoding="utf-8")
        (root / "skills" / "start-issue" / "references").mkdir(parents=True)
        (root / "skills" / "start-issue" / "SKILL.md").write_text("x", encoding="utf-8")
        (root / "skills" / "start-issue" / "references" / "workflow-catalog.md").write_text("`wf-ok`", encoding="utf-8")

        def put(name: str, text: str) -> None:
            (root / "skills" / name).mkdir(exist_ok=True)
            (root / "skills" / name / "SKILL.md").write_text(text, encoding="utf-8")

        put("wf-ok", _wf("wf-ok", "a1, a2 (optional), a3"))
        expect("good workflow passes", check(root) == [])

        put("wf-ok", _wf("wf-ok", "a1, a2, a3, a4, a5, a6"))
        expect("six agents is rejected", any("limit is 5" in p for p in check(root)))

        put("wf-ok", _wf("wf-ok", "a1, ghost"))
        expect("unknown agent is rejected", any("'ghost' not found" in p for p in check(root)))

        put("wf-ok", _wf("wf-ok", "a1", sections=False))
        expect("missing gate sections are rejected", any("missing section" in p for p in check(root)))

        put("wf-ok", _wf("wf-wrong", "a1"))
        expect("name must equal folder", any("!= folder" in p for p in check(root)))

        put("wf-ok", _wf("wf-ok", "a1"))
        put("wf-new", _wf("wf-new", "a1"))
        expect("workflow missing from the catalog is reported", any("does not list wf-new" in p for p in check(root)))

    print("PASS" if not failures else f"FAILED: {failures}")
    return 0 if not failures else 1


def main(argv: list[str]) -> int:
    if "--self-test" in argv:
        return self_test()
    root = Path(__file__).resolve().parent.parent
    problems = check(root)
    for line in problems:
        print("ERROR", line)
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

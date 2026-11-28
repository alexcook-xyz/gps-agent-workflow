#!/usr/bin/env bash
# Install the GPS agents for all Claude Code sessions (user level).
#
#   ./install.sh               link agents into ~/.claude/agents and workflow skills into ~/.claude/skills
#   ./install.sh --dry-run     show what would happen
#   ./install.sh --uninstall   remove only the links that point into this repo
#
# Symlinks mean `git pull` here updates every session. An existing file with the same name is never overwritten;
# it is skipped and reported. The agents load skills from genealogy-agent-skills; install that repo too.
set -eu

repo="$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")" && pwd)"
dest="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/agents"
mode="install"; dry=0
for a in "$@"; do
  case "$a" in
    --dry-run) dry=1 ;;
    --uninstall) mode="uninstall" ;;
    -h|--help) sed -n '2,9p' "$0"; exit 0 ;;
    *) echo "unknown option: $a" >&2; exit 2 ;;
  esac
done
run() { if [ "$dry" = 1 ]; then echo "  [dry-run] $*"; else "$@"; fi; }

skills_dest="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills"
run mkdir -p "$dest" "$skills_dest"
count=0
for f in "$repo"/agents/*.md; do
  name="$(basename "$f")"; target="$dest/$name"
  if [ "$mode" = "uninstall" ]; then
    if [ -L "$target" ] && [ "$(readlink -f "$target")" = "$(readlink -f "$f")" ]; then run rm "$target"; echo "  removed $name"; count=$((count+1)); fi
    continue
  fi
  if [ -L "$target" ] && [ "$(readlink -f "$target")" = "$(readlink -f "$f")" ]; then echo "  ok      $name"; continue; fi
  if [ -e "$target" ] || [ -L "$target" ]; then echo "  skip    $name: a different file exists (left untouched)"; continue; fi
  run ln -s "$f" "$target"; echo "  link    $name"; count=$((count+1))
done
for d in "$repo"/skills/*/; do
  name="$(basename "$d")"; target="$skills_dest/$name"; d="${d%/}"
  if [ "$mode" = "uninstall" ]; then
    if [ -L "$target" ] && [ "$(readlink -f "$target")" = "$(readlink -f "$d")" ]; then run rm "$target"; echo "  removed skill $name"; count=$((count+1)); fi
    continue
  fi
  if [ -L "$target" ] && [ "$(readlink -f "$target")" = "$(readlink -f "$d")" ]; then echo "  ok      skill $name"; continue; fi
  if [ -e "$target" ] || [ -L "$target" ]; then echo "  skip    skill $name: a different folder exists (left untouched)"; continue; fi
  run ln -s "$d" "$target"; echo "  link    skill $name"; count=$((count+1))
done
echo "$mode: $count item(s). Start a new Claude Code session to load them."

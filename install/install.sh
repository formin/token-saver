#!/usr/bin/env bash
# token-saver installer (macOS / Linux)
# Copies the skill into Claude, Codex, Antigravity, and hermes-agent skill folders.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
root="$(dirname "$here")"   # repo root (install/ lives under it)
uh="$HOME"

install_skill() {
  mkdir -p "$1/scripts"
  cp "$root/SKILL.md"                 "$1/SKILL.md"
  cp "$root/scripts/weekly_report.py" "$1/scripts/weekly_report.py"
  echo "  installed -> $1"
}

# 1) Claude Code
install_skill "$uh/.claude/skills/token-saver"

# 2) Codex CLI (+ interface)
install_skill "$uh/.codex/skills/token-saver"
mkdir -p "$uh/.codex/skills/token-saver/agents"
cp "$root/agents/openai.yaml" "$uh/.codex/skills/token-saver/agents/openai.yaml"

# 3) Antigravity (+ slash command)
install_skill "$uh/.gemini/antigravity/skills/token-saver"
if [ -d "$uh/.gemini/commands" ]; then
  cp "$root/commands/token_saver.toml" "$uh/.gemini/commands/token_saver.toml"
  echo "  installed -> $uh/.gemini/commands/token_saver.toml"
fi

# 4) hermes-agent (category: software-development)
install_skill "$uh/.hermes/skills/software-development/token-saver"

echo ""
echo "token-saver installed for Claude / Codex / Antigravity / hermes-agent."
echo "New skills are usually picked up on the next agent session."

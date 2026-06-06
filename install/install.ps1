# token-saver installer (Windows / PowerShell)
# Copies the skill into Claude, Codex, Antigravity, and hermes-agent skill folders.
$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Split-Path -Parent $here          # repo root (install/ lives under it)
$uh   = $env:USERPROFILE

function Install-Skill([string]$dir) {
  New-Item -ItemType Directory -Force -Path $dir, "$dir\scripts" | Out-Null
  Copy-Item "$root\SKILL.md"                  "$dir\SKILL.md"                  -Force
  Copy-Item "$root\scripts\weekly_report.py"  "$dir\scripts\weekly_report.py" -Force
  Write-Host "  installed -> $dir"
}

# 1) Claude Code
Install-Skill "$uh\.claude\skills\token-saver"

# 2) Codex CLI (+ interface)
Install-Skill "$uh\.codex\skills\token-saver"
New-Item -ItemType Directory -Force -Path "$uh\.codex\skills\token-saver\agents" | Out-Null
Copy-Item "$root\agents\openai.yaml" "$uh\.codex\skills\token-saver\agents\openai.yaml" -Force

# 3) Antigravity (+ slash command)
Install-Skill "$uh\.gemini\antigravity\skills\token-saver"
if (Test-Path "$uh\.gemini\commands") {
  Copy-Item "$root\commands\token_saver.toml" "$uh\.gemini\commands\token_saver.toml" -Force
  Write-Host "  installed -> $uh\.gemini\commands\token_saver.toml"
}

# 4) hermes-agent (category: software-development)
Install-Skill "$uh\.hermes\skills\software-development\token-saver"

Write-Host ""
Write-Host "token-saver installed for Claude / Codex / Antigravity / hermes-agent."
Write-Host "New skills are usually picked up on the next agent session."

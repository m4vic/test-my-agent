#!/bin/sh
# Install the test-my-agent skill without Node. (With Node, `npx skills add m4vic/test-my-agent`
# does the same for 40+ tools. Claude Code can also use: /plugin marketplace add m4vic/test-my-agent)
#
#   sh install.sh                  ./.agents/skills   shared folder: Codex, Antigravity, Cursor, Gemini CLI
#   sh install.sh --tool claude    ./.claude/skills   Claude Code
#   sh install.sh --tool cursor    ./.cursor/skills   Cursor
#   sh install.sh --tool gemini    ./.gemini/skills   Gemini CLI
#   sh install.sh --tool copilot   ./.github/skills   GitHub Copilot
#   add --global to install for every project (in your home folder) instead of this one
#
# It only copies text files. Nothing is downloaded or run.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
TOOL=agents; GLOBAL=0
while [ $# -gt 0 ]; do
  case "$1" in
    --tool) TOOL="${2:-}"; shift 2 ;;
    --global) GLOBAL=1; shift ;;
    --claude) TOOL=claude; shift ;;   # older spelling
    *) echo "usage: sh install.sh [--tool agents|claude|cursor|gemini|copilot] [--global]"; exit 2 ;;
  esac
done
case "$TOOL" in
  agents)  P=".agents/skills";  G="$HOME/.agents/skills" ;;
  claude)  P=".claude/skills";  G="$HOME/.claude/skills" ;;
  cursor)  P=".cursor/skills";  G="$HOME/.cursor/skills" ;;
  gemini)  P=".gemini/skills";  G="$HOME/.gemini/skills" ;;
  copilot) P=".github/skills";  G="$HOME/.copilot/skills" ;;
  *) echo "unknown tool '$TOOL' (use agents, claude, cursor, gemini or copilot)"; exit 2 ;;
esac
[ "$GLOBAL" = 1 ] && DEST="$G" || DEST="$P"
mkdir -p "$DEST"
rm -rf "$DEST/test-my-agent"
cp -R "$HERE/skills/test-my-agent" "$DEST/test-my-agent"
echo "installed to $DEST/test-my-agent"
echo "now ask your coding agent: \"test-my-agent scan\"  (or: \"test my agent\")"

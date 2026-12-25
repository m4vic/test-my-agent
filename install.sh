#!/bin/sh
# Install the test-my-agent skill for Codex, Antigravity, Cursor or Claude Code.
# Claude Code users can instead run:  /plugin marketplace add m4vic/test-my-agent
#
#   sh install.sh            -> ./.agents/skills/test-my-agent   (this project: Codex, Antigravity, Cursor)
#   sh install.sh --claude   -> ./.claude/skills/test-my-agent   (this project: Claude Code)
#   sh install.sh --global   -> ~/.agents/skills/test-my-agent   (every project)
#
# It only copies text files. Nothing is downloaded or run.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
case "${1:-}" in
  --claude) DEST=".claude/skills" ;;
  --global) DEST="$HOME/.agents/skills" ;;
  "")       DEST=".agents/skills" ;;
  *) echo "usage: sh install.sh [--claude|--global]"; exit 2 ;;
esac
mkdir -p "$DEST"
rm -rf "$DEST/test-my-agent"
cp -R "$HERE/skills/test-my-agent" "$DEST/test-my-agent"
echo "installed to $DEST/test-my-agent"
echo "now ask your coding agent: \"test my agent\"  (or name a command: scan, test-tools, test-rag, ...)"

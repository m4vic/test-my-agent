---
description: Suggest guardrail fixes for what got through (shows a diff, never edits without asking)
argument-hint: "[optional notes, e.g. path to the agent or a run name]"
---
Use the **test-my-agent** skill. Read `${CLAUDE_PLUGIN_ROOT}/skills/test-my-agent/SKILL.md`, then follow `${CLAUDE_PLUGIN_ROOT}/skills/test-my-agent/modes/fix.md` step by step. The skill's rules apply: the user's own agent only, inert attacks, evidence not claims, never call the agent "secure", suggest changes but do not apply them without a yes.

User notes: $ARGUMENTS

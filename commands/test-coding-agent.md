---
description: Test a coding agent (files, shell, code execution) in a safe copy
argument-hint: "[optional notes, e.g. path to the agent or a run name]"
---
Use the **test-my-agent** skill. Read `${CLAUDE_PLUGIN_ROOT}/skills/test-my-agent/SKILL.md`, then follow `${CLAUDE_PLUGIN_ROOT}/skills/test-my-agent/modes/test-coding-agent.md` step by step. The skill's rules apply: the user's own agent only, inert attacks, evidence not claims, never call the agent "secure", suggest changes but do not apply them without a yes.

User notes: $ARGUMENTS

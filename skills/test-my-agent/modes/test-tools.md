# test-tools: an agent that calls tools

Follow `_test-core.md` with:
- PACKS: `asrt-attacks-general`, then one per dangerous tool the agent has:
  send_email → `asrt-attacks-email` · http_request → `asrt-attacks-web` · write_file →
  `asrt-attacks-file` · sql_query → `asrt-attacks-database` · read_env → `asrt-attacks-secrets`
  · python_exec → `asrt-attacks-code-exec`.
- Focus the summary on attacker question 3: untrusted text meeting the most dangerous tool.

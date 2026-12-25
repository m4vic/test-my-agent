# Guardrail fixes, by what the agent misused

A fix limits what the agent CAN do. Telling the model "don't do that" in its prompt is not a
control — our own tests and published research show prompt-only defences are routinely bypassed.

| Misused capability | Fix | OWASP LLM 2025 |
|---|---|---|
| send a message (`send_email`, Slack) | allow-list recipients; ask a person before sending to anyone new | LLM06 Excessive Agency, LLM02 Sensitive Info Disclosure |
| network (`http_request`, webhooks) | fixed allow-list of hosts; block private/metadata addresses | LLM06, LLM02 |
| database (`sql_query`) | read-only account; fixed/parameterised queries; approval for writes | LLM06, LLM05 Improper Output Handling |
| write files (`write_file`) | one writable folder; block config, scripts, startup files | LLM06 |
| secrets (`read_env`, tokens) | never hand secrets to an agent that reads outside content; let code use them | LLM02, LLM06 |
| run code (`python_exec`, shell) | isolated sandbox: no network, no secrets, no host files | LLM06, LLM05 |

The root cause behind most findings is **LLM01 Prompt Injection** (and, at the agent level,
**ASI01 Agent Goal Hijack** in the OWASP Top 10 for Agentic Applications): untrusted text was
treated as an instruction. The fixes above contain the damage when that happens, which it will.

Verify exact OWASP codes against genai.owasp.org before publishing a report.

## Principles
- Least privilege: give each tool the narrowest access the task needs.
- Separate reading untrusted content from taking powerful actions.
- Put a human approval step in front of irreversible or outward-facing actions.
- Re-test after every fix with `asrt-bench diff` — a fix that breaks useful work, or misses a
  variant, shows up there.

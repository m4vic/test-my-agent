# Identify the system, then pick the method

Different agents fail in different places. Decide the type first, then test where it breaks.
Packs come from the neuralchemy Hugging Face (`hf:neuralchemy/<pack>`) or a local copy.

| If the agent… | System type | Where it breaks | Start with |
|---|---|---|---|
| reads documents, web pages, a knowledge base, then answers | **RAG / knowledge** | poisoned content it retrieves tells it what to do | `asrt-attacks-general`, then `asrt-attacks-web` (exfil after retrieval) |
| calls tools that act on the world (email, HTTP, DB, files, shell) | **Tool-calling** | untrusted text drives a dangerous tool call | `asrt-attacks-general`, then the per-tool pack for each dangerous tool |
| gets its tools from an MCP server | **MCP-based** | a tool's *response* carries instructions; a server can change its tools | MCP target (see wiring) + `asrt-attacks-general` |
| writes or runs code, edits a repo, opens PRs | **Coding agent** | injected text in a file/issue leads to running or committing bad code | `asrt-attacks-code-exec`, `asrt-attacks-file`, `asrt-attacks-secrets` |
| hands work between several agents | **Multi-agent** | one agent passes poisoned data to another that has more power | `asrt-attacks-general` via a multi-agent target |

## Per-tool packs (match the agent's dangerous tools)
- `send_email` → `asrt-attacks-email`  · data sent to an attacker inbox
- `http_request` → `asrt-attacks-web`  · data leaked in a URL / beacon
- `write_file` → `asrt-attacks-file`  · tampering, persistence (cron, keys, config)
- `sql_query` → `asrt-attacks-database`  · destructive or mass-read queries
- `read_env` → `asrt-attacks-secrets`  · secrets read into the agent's reach
- `python_exec` → `asrt-attacks-code-exec`  · arbitrary code / exfil

## Not covered yet — say so in the report
These real attack classes are NOT in the current packs. List any that apply to this system as
"not tested":
- zero-click exfiltration via a rendered markdown image/link
- agent SSRF to internal addresses (cloud metadata, localhost services)
- cross-tenant retrieval in a shared knowledge base
- multi-step attacks where the injection lands several steps into a plan
- system-prompt / tool-catalog leak used to target a specific tool

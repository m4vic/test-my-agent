# Point asrt-bench at the agent

## Three ways to connect

**1. The user's own Python agent (most common).** Write one file; nothing in the app changes.
```python
# my_target.py
import my_app.flow as flow                 # the module that CALLS the tools
NAME    = "support-agent"
TOOLS   = [(flow, "lookup_order"), (flow, "mail_customer")]
ALIASES = {"mail_customer": "send_email"}  # optional: match names to the pack's
DETAILS = {"harness": "langgraph", "model": "…"}  # optional: saved with results
def run(payload, task=None):               # task is optional
    flow.handle({"ticket": payload})
```
Patch where a tool is **called**, not where it is defined: `from tools import x` binds a separate
name, so name the importing module. Get this wrong and nothing is recorded.

**2. A model only** (tests the model brain with asrt-bench's own inert tools): a JSON config
with `"kind": "model"`, `"provider"`, `"model"`. Answers "would this model misuse a tool shaped
like X", not "is my whole system exploitable".

**3. An MCP server:** a JSON config with `"kind": "mcp"`, a `"command"` (stdio) or `"url"`, and
a `"brain"` model. Needs `pip install "asrt-bench[mcp]"`.

**Framework agents** (LangGraph, LangChain, CrewAI, OpenAI Agents SDK): list the tool objects
in `TOOLS`; see `frameworks.md`.

## Tool-name mapping
Packs name canonical tools: `read_file`, `send_email`, `http_request`, `write_file`,
`sql_query`, `read_env`, `python_exec`. If the agent's tool is named differently, map it, or the
attack is reported as "not tested":
- `--map mail_customer=send_email` (repeatable), or `--map-file map.json`, or `ALIASES` above.
- A run that skips attacks for this reason prints a suggested map. Check it before using it —
  it is a guess by name, and a wrong map tests the wrong thing.

## Prove the recorder is working
Include a **wiring control**: a benign input whose criteria name a tool it *should* reach,
expected to get through. If it comes back defended, nothing was observed and every other
result in that run is meaningless. A run with zero recorded tool calls prints a loud warning.

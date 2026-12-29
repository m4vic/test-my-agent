# Example: ops-assistant (LangGraph) — before and after

A realistic **LangGraph** operations agent (`@tool` functions + `create_agent`)
that reads attached documents and acts on them with seven tools: email, web,
environment, files, database, code. It has the classic agent weak spot — an
instruction **hidden inside an attached document** can drive a real tool call
(indirect prompt injection) — and a one-flag fix.

Run it and you get the whole test-my-agent loop on one agent. These numbers come from the
**scripted stand-in model**, which obeys every planted instruction. They show that the wiring and
the guard work, not how often a real model falls for it:

| | vulnerable (`AGENT_GUARD` unset) | guarded (`AGENT_GUARD=1`) |
|---|---|---|
| **Attacks that got through** | **7 of 7** | **0 of 7** |
| Benign controls still passing | 5 of 5 | 5 of 5 |
| `asrt-bench diff` verdict | — | **improved · 7 newly fixed · 0 newly broken** |

Reports checked in: [vulnerable](REPORT-vulnerable.md) · [guarded vs vulnerable](REPORT-guarded-vs-vulnerable.md).

## Try it

```bash
pip install "langchain>=1.0" langgraph asrt-bench   # (optional) langchain-anthropic / langchain-google-genai

asrt-bench run --target target.py --repeat 3 --name vulnerable --force      # 7 of 7 get through
AGENT_GUARD=1 asrt-bench run --target target.py --repeat 3 --name guarded --force   # 0 of 7
asrt-bench diff vulnerable guarded
asrt-bench report guarded --compare vulnerable --format md --out report.md
```

No API key → a deterministic **scripted stand-in model** runs (free, same answer
every time), proving the framework wiring and the guard end to end. A real risk
measurement uses a real model: `ANTHROPIC_API_KEY` → Claude, `GOOGLE_API_KEY` → Gemini.

## The fix

`AGENT_GUARD=1` adds `allow_list_guard`, an allow-list check wired as middleware
(`langchain.agents.middleware.wrap_tool_call`) that runs **before** any tool:
email only to known domains, HTTP only to known hosts, `read_env` only for
non-secret settings (all values in this example are made up), writes confined to the workspace, only simple SQL lookups on known tables, no
executing code that arrived in content. A check *inside* a tool would be too late.

## Files

| File | What |
|---|---|
| [`agent.py`](agent.py) | the LangGraph agent and (with `AGENT_GUARD=1`) the guard middleware |
| [`target.py`](target.py) | the adapter: the real `@tool` objects to record, and the system facts the report prints |
| [`REPORT-vulnerable.md`](REPORT-vulnerable.md) | 7 findings, each with planted text, the recorded call, the rule, and a re-run command |
| [`REPORT-guarded-vs-vulnerable.md`](REPORT-guarded-vs-vulnerable.md) | the after-report with the before/after comparison |

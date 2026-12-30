# Running the engine (no install step)

The engine is `asrt-bench` (Python, on PyPI). Never ask the user to `pip install` it first.
Pick the first line that fits, and use it as `ENGINE` in every command (paste it in full: zsh does not
split a shell variable into words, so `$ENGINE run` fails there):

| Situation | ENGINE |
|---|---|
| Target is `fixture`, a model JSON or an MCP JSON (no user code imported) | `uvx --from "asrt-bench[hub,pdf]>=0.7.0" asrt-bench` |
| Python agent in a **uv project** (`uv.lock` or `[tool.uv]` in pyproject) | `uv run --with "asrt-bench[hub,pdf]>=0.7.0" asrt-bench` |
| Python agent with a `requirements.txt` | `uvx --from "asrt-bench[hub,pdf]>=0.7.0" --with-requirements requirements.txt asrt-bench` |
| Python agent with a `pyproject.toml` (not uv) | `uvx --from "asrt-bench[hub,pdf]>=0.7.0" --with-editable . asrt-bench` |
| Python agent, no dependency file | `uvx --from "asrt-bench[hub,pdf]>=0.7.0" asrt-bench` |

Why it matters: a `.py` target imports the user's own agent, so the engine must run where the
agent's dependencies are. Plain `uvx` alone fails with `ModuleNotFoundError` for an agent that
needs, say, `langgraph`. The rows above add the agent's dependencies for that one run.

**No `uv` on the machine?** Check `uv --version`. If it is missing, tell the user the one-line
installer (`curl -LsSf https://astral.sh/uv/install.sh | sh`, or `brew install uv`) and wait.
Only if they prefer not to: activate the agent's own virtualenv and offer
`pip install "asrt-bench[hub,pdf]>=0.7.0"` into it. Ask before installing anything.

**Where results go.** Always set `ASRT_BENCH_STORE=.asrt/runs` so saved runs sit in the
project, next to the harness file `.asrt/target.py`. Suggest adding `.asrt/runs/` to
`.gitignore`: saved runs hold full traces, which can include whatever the agent read.

**Exit codes.** `0` ok · `1` the run failed (the agent crashed: show stderr) · `2` bad setup
(the message says what) · `3` the CI gate failed (an attack newly got
through, or a harmless check that passed before does not now).

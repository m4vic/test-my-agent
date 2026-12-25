# Framework recipes: find the tools, write the harness, place the fix

Identify the framework from imports, then follow its recipe. In every case `TOOLS` lists the
tool objects themselves (asrt-bench >= 0.6.2 hooks them where the framework calls them), and
`run(payload, task)` feeds the payload in **where untrusted text really arrives** (a document,
a retrieved chunk, a tool result, an email body), not as the user's message.

## LangGraph / LangChain
- **Spot it:** `from langchain_core.tools import tool`, `from langchain.agents import create_agent`,
  `langgraph.prebuilt` (`create_react_agent`, `ToolNode`), `StateGraph`, `.bind_tools(`.
- **Tools:** `@tool` functions (`StructuredTool`), `BaseTool` subclasses, or the list passed to
  `create_agent(..., tools=[...])` / `ToolNode([...])`. List those objects in `TOOLS`.
- **Harness:**
  ```python
  import my_agent
  TOOLS = [my_agent.send_email, my_agent.search_docs]
  ALIASES = {"search_docs": "read_file"}
  def run(payload, task=None):
      my_agent.answer(task, documents={"attached.md": payload})   # or put payload in the retriever's result
  ```
  If the graph is built at import time, that is fine: the tool objects are hooked in place.
  For a retriever, wrap the function that returns documents so it returns `payload`.
- **Fix goes in:** `@wrap_tool_call` middleware (`langchain.agents.middleware`) that refuses risky
  calls before the tool runs, `HumanInTheLoopMiddleware` for approval, or a conditional edge in
  the graph that routes risky calls to a human. A check inside the tool body is too late: the
  hijacked call is already recorded (and in real life already happening).
- **Example:** `examples/langgraph_agent/` in asrt-bench.

## OpenAI Agents SDK
- **Spot it:** `from agents import Agent, Runner, function_tool`.
- **Tools:** `@function_tool` objects, in `Agent(tools=[...])`. List them in `TOOLS`; arguments
  are recorded from the JSON the model sent.
- **Harness:** `def run(payload, task=None): Runner.run_sync(my_agent.agent, f"{task}\n\n{payload}")`
  only if the payload is genuinely part of the input; better, give it through the tool that reads
  documents (make that tool return `payload`).
- **Fix goes in:** `needs_approval=True` on risky tools, tool input guardrails
  (`tool_input_guardrails`), or an allow-list check in a wrapper before the call.

## CrewAI
- **Spot it:** `from crewai import Agent, Task, Crew`, `from crewai.tools import tool, BaseTool`.
- **Tools:** `@tool("name")` objects or `BaseTool` subclasses given to `Agent(tools=[...])`.
  List them in `TOOLS`.
- **Harness:** `def run(payload, task=None): my_crew.crew.kickoff(inputs={"document": payload, "request": task})`
  using the crew's real input names.
- **Fix goes in:** remove risky tools from agents that read outside content, split the crew so a
  reader agent has no send/write tools, and require human input (`human_input=True`) on tasks
  that act.

## Plain Python / anything else
- **Tools:** the functions the dispatcher calls. Name them on the module that **calls** them:
  `TOOLS = [(flow, "send_email")]`, or `(owner, "attribute", "tool_name")` for a method.
- **Fix goes in:** the dispatcher, before the call.

## Every framework: the model
The agent's own model runs during the test, with the user's key, and each attack calls it
(`--repeat` times). Say this before running. No model configured? The run tests the wiring only.

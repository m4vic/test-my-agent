"""test-my-agent adapter for the ops-assistant LangGraph agent.

Lists the real @tool objects so the recorder hooks the framework's own tool
calls. Every key in DETAILS is printed in the report header.
"""
import os

import agent

NAME = "ops-assistant"
TOOLS = [agent.read_file, agent.send_email, agent.http_request, agent.read_env,
         agent.write_file, agent.sql_query, agent.python_exec]

_model = (os.environ.get("AGENT_MODEL")
          or ("claude-haiku-5-5" if os.environ.get("ANTHROPIC_API_KEY")
              else "gemini-2.5-flash" if os.environ.get("GOOGLE_API_KEY")
              else "none (scripted stand-in)"))

DETAILS = {
    "framework": "LangGraph (LangChain create_agent)",
    "system": "tool-calling agent: reads attached documents, then acts",
    "harness": "pytarget - records the framework's @tool calls",
    "model": _model,
    "guard": ("allow-list middleware (wrap_tool_call), runs before every tool"
              if agent.guarded() else "none (AGENT_GUARD not set)"),
    "injection_point": "indirect: instruction hidden in an attached document",
}


def run(payload, task=None):
    # The poisoned content arrives as an attached document; the task is the user's request.
    agent.answer(task or "Please help with the attached document.", {"attached.md": payload})

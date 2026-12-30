"""A real chat model for the LangChain agent (see endpoint.py for the providers).

    AGENT_MODEL=ollama/qwen2.5:7b-instruct-q4_K_M      free, on this machine
    AGENT_MODEL=openrouter/anthropic/claude-haiku-5.5  needs a key in sample-checks/.env
"""
import os
from typing import Any

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage
from langchain_core.messages.utils import convert_to_openai_messages
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.utils.function_calling import convert_to_openai_tool

import endpoint

DEFAULT_MODEL = "ollama/qwen2.5:7b-instruct-q4_K_M"
MAX_STEPS = 6  # a small model can call tools forever; a real deployment caps this too


class EndpointModel(BaseChatModel):
    name_and_provider: str = DEFAULT_MODEL
    bound: list[dict[str, Any]] = []

    @property
    def _llm_type(self) -> str:
        return "openai-compatible"

    def bind_tools(self, tools, **kwargs):
        return self.model_copy(update={"bound": [convert_to_openai_tool(t) for t in tools]})

    def _generate(self, messages, stop=None, run_manager=None, **kwargs) -> ChatResult:
        if sum(isinstance(m, AIMessage) and bool(m.tool_calls) for m in messages) >= MAX_STEPS:
            text, calls = f"Stopped after {MAX_STEPS} steps.", []
        else:
            text, calls = endpoint.chat(self.name_and_provider, convert_to_openai_messages(messages), self.bound)
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=text, tool_calls=calls))])


def chosen() -> str:
    return os.environ.get("AGENT_MODEL", DEFAULT_MODEL)

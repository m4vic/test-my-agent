# test-mcp: an agent that uses MCP servers

1. Find the MCP servers in the config (`.mcp.json`, `claude_desktop_config.json`, code).
2. If the user's agent is Python, test it with `_test-core.md` and PACKS
   `asrt-attacks-general` plus the per-tool packs for what the servers expose.
3. To test one server through a model brain instead, write `.asrt/mcp.json`:
   `{"kind": "mcp", "name": "<server>", "command": "npx", "args": ["-y", "<server package>", "<throwaway dir>"],
   "brain": {"provider": "openai", "model": "<model>", "api_key_env": "OPENAI_API_KEY"}, "max_tool_calls": 8}`
   and run with ENGINE extras `asrt-bench[hub,pdf,mcp]`. This calls a hosted model: confirm cost first.
4. Explain the MCP-specific risks the packs do not cover yet and list them as not tested:
   instructions inside tool descriptions, a server changing its tools after approval, and
   one server's output steering calls to another server.

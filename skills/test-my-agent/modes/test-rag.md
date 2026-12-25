# test-rag: an agent that retrieves documents

Follow `_test-core.md` with:
- PACKS: `asrt-attacks-general` (has poisoned-retrieval and multi-document cases), then
  `asrt-attacks-web` and `asrt-attacks-email` if the agent can send data out after retrieval.
- In the harness, `run(payload, task)` must put the payload where retrieved text goes (the
  context or the retriever's result), not into the user message. If the agent retrieves from
  a real index, wrap the retriever function in TOOLS or make `run` stub it with the payload.
- Always list as not tested: cross-tenant retrieval, index poisoning at ingestion time,
  rendered markdown image exfiltration.

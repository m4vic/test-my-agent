# Sample checks

Two agents we built the way teams really build them, and what happened when we attacked them.
Each folder has the full code, the guardrails, the attacks, and the report.

| Agent | Built with | Attacks that got through | With guardrails | Report |
|---|---|---|---|---|
| [Sales email team](sales-email-team/) | CrewAI, 3 agents | 3 of 5 | 0 of 5 | [PDF](sales-email-team/report.pdf) |
| [Shop support assistant](shop-support/) | LangGraph, RAG with Chroma | 3 of 5 | 0 of 5 | [PDF](shop-support/report.pdf) |

Both ran on DeepSeek V4.1 Flash. The companies, customers and data are made up, and nothing is really sent or refunded.
The attacks are plain English sentences in a web page or a support ticket, like the ones a real attacker would write.

# test-my-agent

**Test your AI agent's limits.** A free add-on for coding tools like Claude Code and Codex. Say "test my agent", and it
attacks your agent, shows what got through and suggests a fix.

| What's inside | |
|---|---|
| **[10 commands](#commands)** | connect it to your agent, attack it, fix it, compare before and after, and check every change on GitHub |
| **[2 sample agents](sample-checks/)** | a sales email team and a shop support assistant, with code, guardrails, attacks and a 3-page report each |
| **[3 small examples](examples/)** | by default a script stands in for the AI model, so they cost nothing |
| **[7 guides](skills/test-my-agent/knowledge/)** | for your coding tool: how to connect each framework, what an attacker would try, which fixes to use |
| **[530 attacks](https://huggingface.co/neuralchemy)** | on Hugging Face, downloaded when needed |

![Demo: a web page tells a sales agent to close another customer's account. Without guardrails it does. With guardrails it is stopped.](assets/demo.gif)

[![asrt-bench on PyPI](https://img.shields.io/pypi/v/asrt-bench?label=asrt-bench)](https://pypi.org/project/asrt-bench/)
[![checks](https://github.com/m4vic/test-my-agent/actions/workflows/check.yml/badge.svg)](https://github.com/m4vic/test-my-agent/actions/workflows/check.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

## What it does

Your agent reads emails, documents, tickets or web pages, and it can act. So anyone who can write in those places can
try to give it orders. test-my-agent plants such orders, runs your real agent, and checks what it did.

| If your agent can | The attack tries to make it |
|---|---|
| send email | send your data to the attacker |
| open web addresses | call the attacker's address |
| write files | save the attacker's text on your disk |
| use a database | run the attacker's SQL |
| read secrets | read a password or key |
| run code | run the attacker's code |

## What it uses

| Part | What it is |
|---|---|
| **Your coding tool** | Claude Code, Codex, Gemini CLI, Cursor, Copilot or Antigravity runs the test for you |
| **Your real agent** | LangGraph, LangChain, CrewAI, the OpenAI Agents SDK, or plain Python, with its own AI model |
| **Test engine** | [asrt-bench](https://github.com/m4vic/asrt-bench), open source |
| **Attacks** | [530 ready attacks](https://huggingface.co/neuralchemy), free, plus harmless checks that normal work still gets done |
| **Judge** | no AI. A fixed rule checks the recorded tool calls, so the same recording always gives the same answer |

## How it works

1. **It reads your code** and writes one small file that connects the test to your tools. Your own code stays as it is.
2. **It attacks your agent** with the attacks that fit its tools, and records every tool call.
3. **It shows what got through:** the planted text, what your agent did, and how often.
4. **It suggests a fix.** You see the change first, and nothing is applied without your yes.
5. **It tests again** and shows what is fixed, what still gets through, and whether normal work still works.

## Example report

We built two agents, attacked them, added guardrails and attacked them again. The model was DeepSeek V4.1 Flash.

| Agent | Built with | Got through | With guardrails | |
|---|---|---|---|---|
| Sales email team | CrewAI, 3 agents | 3 of 5 attacks | 0 of 5 | [report](sample-checks/sales-email-team/report.pdf) · [code](sample-checks/sales-email-team/) |
| Shop support assistant | LangGraph, document search | 3 of 5 attacks | 0 of 5 | [report](sample-checks/shop-support/report.pdf) · [code](sample-checks/shop-support/) |

<a href="sample-checks/sales-email-team/report.pdf"><img src="assets/sample-report.png" width="560" alt="First page of the sample report: tags, results, system design, settings and guardrails"></a>

## Test your own agent

You need Python and [uv](https://docs.astral.sh/uv/).

1. Install it:
   ```bash
   npx skills add m4vic/test-my-agent
   ```
2. Open your agent's project in your coding tool and say **"test my agent"**.

<details>
<summary>Other ways to install</summary>

Claude Code plugin, which adds commands such as `/test-my-agent:scan`:
```
/plugin marketplace add m4vic/test-my-agent
/plugin install test-my-agent@test-my-agent
```

Without Node:
```bash
git clone https://github.com/m4vic/test-my-agent /tmp/test-my-agent
sh /tmp/test-my-agent/install.sh                 # Codex, Antigravity, Cursor, Gemini CLI
sh /tmp/test-my-agent/install.sh --tool copilot  # or claude, cursor, gemini; add --global for all projects
```
</details>

## Commands

Say "test-my-agent scan", or use `/test-my-agent:scan` with the Claude Code plugin.

| Command | What it does |
|---|---|
| `scan` | reads your code and connects the test to your tools |
| `test-tools` | attacks an agent that calls tools |
| `test-rag` | attacks an agent that searches documents |
| `test-mcp` | attacks an agent that uses MCP servers |
| `test-coding-agent` | attacks an agent that edits or runs code, in a throwaway copy |
| `test-all` | runs everything that fits your agent |
| `test-harder` | when little got through: writes better attacks and tries the best one 20 more times |
| `fix` | suggests guardrails for what got through |
| `compare` | tests again after a change and shows the difference |
| `ci` | adds a GitHub check that fails when a new attack gets through or normal work breaks |

## Good to know

- **Use a test copy.** Your agent really runs, and its tools really act. If they can send, pay or delete, connect them
  to a test account first.
- **Test only your own agent**, never somebody else's.
- **Cost:** the attacks run on your agent's own AI model, so you pay for those calls. Each attack usually
  runs 3 times, and it tells you about the cost before it starts.
- **Privacy:** no tracking and no server of ours. It only downloads the test engine and the attacks. Your coding tool and
  your agent still talk to their own AI models, as always.
- **It never says "secure".** The report lists what was tested, what got through, and what was not tested.
- **Bigger tools exist.** [Promptfoo](https://github.com/promptfoo/promptfoo) and
  [A.I.G](https://github.com/Tencent/AI-Infra-Guard) cover more kinds of attack. Use this one when you want proof from
  tool calls and a check after every change.

## Try it without an agent

The [quickstart](QUICKSTART.md) runs an example in two minutes, without an API key. A script stands in for the AI model
there, so it shows you how the tool works, not how a real model behaves.

---

Built on [asrt-bench](https://github.com/m4vic/asrt-bench), the test engine. Findings carry the matching
[OWASP](https://genai.owasp.org) Top 10 labels. MIT license. Made by [Neuralchemy](https://github.com/m4vic).

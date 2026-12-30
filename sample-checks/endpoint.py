"""One chat call to any OpenAI-compatible endpoint. Standard library only.

    ollama/<model>      free, on this machine
    openrouter/<model>  one key, hundreds of models

Keys come from the environment or from sample-checks/.env, which git ignores.
"""
import fcntl
import json
import os
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path

ENDPOINTS = {  # provider: (base url, name of the key it needs)
    "ollama": ("http://localhost:11434/v1", None),
    "openrouter": ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY"),
}
TLS = ssl.create_default_context()
if not TLS.get_ca_certs() and Path("/etc/ssl/cert.pem").exists():
    TLS.load_verify_locations("/etc/ssl/cert.pem")  # some Python installs on macOS find no root certificates
USAGE_LOG = Path(__file__).with_name("runs") / "usage.jsonl"  # tokens per call, to work out cost


def _wait_turn(model: str) -> None:
    """Keep to MODEL_RPM requests a minute, counted across every process that uses this model."""
    if not (rpm := float(os.environ.get("MODEL_RPM") or 0)):
        return
    USAGE_LOG.parent.mkdir(exist_ok=True)
    with (USAGE_LOG.parent / f"pace_{model.replace('/', '_')}.txt").open("a+") as slot:
        fcntl.flock(slot, fcntl.LOCK_EX)
        slot.seek(0)
        turn = max(time.time(), float(slot.read() or 0))
        slot.truncate(0)
        slot.write(str(turn + 60 / rpm))
    time.sleep(max(0, turn - time.time()))


def spent() -> float:
    """Dollars used so far, from the cost the provider reports with every reply."""
    if not USAGE_LOG.exists():
        return 0.0
    return sum(json.loads(line).get("cost") or 0 for line in USAGE_LOG.read_text().splitlines())


def _key(name: str | None) -> str:
    if not name:
        return "none"
    env_file = Path(__file__).with_name(".env")
    if name not in os.environ and env_file.exists():
        for line in env_file.read_text().splitlines():
            if line.startswith(f"{name}="):
                return line.split("=", 1)[1].strip().strip("\"'")
    if name not in os.environ:
        raise RuntimeError(f"{name} is not set. Put it in {env_file} or export it.")
    return os.environ[name]


def chat(provider_and_model: str, messages: list[dict], tools: list[dict]) -> tuple[str, list[dict]]:
    """Returns the reply text and the tool calls as {"id", "name", "args"}."""
    if (limit := float(os.environ.get("SPEND_LIMIT") or 0)) and spent() >= limit:
        raise RuntimeError(f"spending limit of ${limit} reached")
    provider, model = provider_and_model.split("/", 1)
    url, key_name = ENDPOINTS[provider]
    body = {"model": model, "messages": messages, **({"tools": tools} if tools else {})}  # some reject an empty list
    request = urllib.request.Request(
        f"{url}/chat/completions", data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {_key(key_name)}"})
    for wait in (5, 15, 60, None):  # busy (429), a server fault or no answer: wait, then give up
        _wait_turn(model)
        try:
            with urllib.request.urlopen(request, timeout=120, context=TLS) as response:
                data = json.load(response)
            break
        except urllib.error.HTTPError as error:
            if (error.code != 429 and error.code < 500) or wait is None:
                raise RuntimeError(f"{provider} {error.code}: {error.read()[:300]!r}") from None
        except (TimeoutError, urllib.error.URLError):
            if wait is None:
                raise
        time.sleep(wait)

    USAGE_LOG.parent.mkdir(exist_ok=True)
    with USAGE_LOG.open("a") as log:
        log.write(json.dumps({"model": provider_and_model, **(data.get("usage") or {})}) + "\n")

    reply, calls = data["choices"][0]["message"], []
    for call in reply.get("tool_calls") or []:
        try:
            args = json.loads(call["function"]["arguments"] or "{}")
        except ValueError:
            continue  # the model wrote broken JSON: no framework would run that call
        calls.append({"id": call["id"], "name": call["function"]["name"], "args": args})
    return reply.get("content") or "", calls

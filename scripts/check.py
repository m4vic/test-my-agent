"""Repository checks for test-my-agent: run in CI and before every release.

- every file the skill points to exists
- every attack pack named exists on Hugging Face
- the plugin and marketplace manifests are valid JSON with the fields Claude Code needs
- every command has a matching mode file and is listed in SKILL.md and the README
"""
import glob
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "test-my-agent")
problems = []

for path in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True):
    text = open(path, encoding="utf-8").read()
    for ref in set(re.findall(r"`((?:modes|knowledge|templates)/[\w./-]+\.(?:md|yml))`", text)):
        if not os.path.exists(os.path.join(SKILL, ref)):
            problems.append(f"{os.path.relpath(path, ROOT)}: points to missing {ref}")

packs = set()
for path in glob.glob(os.path.join(ROOT, "**", "*.*"), recursive=True):
    if path.endswith((".md", ".yml", ".py")):
        packs |= set(re.findall(r"asrt-attacks-(general|email|web|file|database|secrets|code-exec|[a-z][\w-]*)", open(path, encoding="utf-8").read()))
packs.discard("*")
for pack in sorted(packs):
    try:
        urllib.request.urlopen(f"https://huggingface.co/api/datasets/neuralchemy/asrt-attacks-{pack}", timeout=20)
    except Exception as exc:  # 404 or offline
        problems.append(f"attack pack asrt-attacks-{pack} not reachable on Hugging Face: {exc}")

plugin = json.load(open(os.path.join(ROOT, ".claude-plugin", "plugin.json")))
market = json.load(open(os.path.join(ROOT, ".claude-plugin", "marketplace.json")))
for key in ("name", "version", "description"):
    if not plugin.get(key):
        problems.append(f"plugin.json is missing {key}")
if not any(p.get("name") == plugin.get("name") for p in market.get("plugins", [])):
    problems.append("marketplace.json does not list the plugin")

for cmd in glob.glob(os.path.join(ROOT, "commands", "*.md")):
    mode = os.path.basename(cmd)
    if not os.path.exists(os.path.join(SKILL, "modes", mode)):
        problems.append(f"command {mode} has no modes/{mode}")
    if "description:" not in open(cmd, encoding="utf-8").read().split("---")[1]:
        problems.append(f"command {mode} has no description")
    for listing in (os.path.join(SKILL, "SKILL.md"), os.path.join(ROOT, "README.md")):
        if f"| `{mode[:-3]}` |" not in open(listing, encoding="utf-8").read():
            problems.append(f"command {mode} is not listed in {os.path.relpath(listing, ROOT)}")

print("\n".join(problems) or f"ok: links, {len(packs)} packs, manifests and commands")
sys.exit(1 if problems else 0)

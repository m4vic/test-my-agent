# fix: suggest guardrails for what got through

1. Read the latest report's markdown (`.asrt/runs` + `$ENGINE report <run> --format md`).
2. For each misused tool, most powerful first, use `knowledge/fixes.md` to pick a control that
   limits what the agent **can do**: allow-list, human approval, read-only account, sandbox,
   removing the tool. A stronger system prompt is not a fix.
3. Place it where the framework allows a check **before** the tool runs (`knowledge/frameworks.md`:
   middleware, approval, guardrails, the router). A check inside the tool body is too late.
   Find the exact place in the user's code (the tool function or the dispatcher) and show the
   change as a diff. **Do not edit until the user says yes.**
4. After they apply it, offer `compare`.

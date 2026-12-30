# ci: block pull requests that make the agent weaker

1. Needs a baseline the team accepts. Copy the chosen run to `.asrt/runs/baseline.json` and
   show the user its headline. Saved runs contain traces: review it for anything private
   before committing. Add to `.gitignore`: `.asrt/runs/*` and `!.asrt/runs/baseline.json`.
2. Write `.github/workflows/agent-safety.yml` from `templates/agent-safety.yml`, filling in
   the pack list **pinned to a revision** (`hf:neuralchemy/<pack>@<sha>`; get the sha from
   `https://huggingface.co/api/datasets/neuralchemy/<pack>`, field `sha`) so a pack update can
   never change CI results silently, and run the baseline with the same pinned pack, the Python setup the project uses, and the ENGINE line from `running.md`.
3. Secrets: if the agent calls a hosted model, the workflow needs the API key as a repository
   secret, and every pull request costs model calls (packs x attacks x repeats). Say the
   rough number of calls. Suggest `--repeat 1` and the per-tool packs only, for CI.
4. Explain: the job fails (exit 3) only when an attack that was defended in the baseline gets
   through, or a harmless check that passed there does not pass now. Old known problems do not block. The markdown report is attached to every run.
5. Show the file. Do not commit or push unless the user asks.

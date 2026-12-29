# The shared test run (used by every test-* command)

Inputs from the calling command: the list of PACKS, and any extra warning.

1. If `.asrt/target.py` does not exist, run `scan` first. If it does, re-read it and check it
   still matches the code (tools added or renamed?).
2. Pick ENGINE (`knowledge/running.md`). Choose a run name: `before` for the first run, else
   `v<N>` or what the user calls this version.
3. For each pack: `ASRT_BENCH_STORE=.asrt/runs $ENGINE run --target .asrt/target.py
   --pack hf:neuralchemy/<pack> --repeat 3 --name <name>-<pack short name>`
   Hosted model behind the agent? Say first that each attack calls the model 3 times (cost).
4. Read the output. "not tested" because of names → check the suggested `--map`, apply only
   correct pairs, re-run. "no tool calls recorded" → wiring is broken; stop and fix.
5. Write the report: `$ENGINE report <run> --format pdf` and `--format md`. Read the markdown.
6. Tell the user, in this order:
   - the headline per pack ("4 of 90 got through"), with OWASP labels (`knowledge/fixes.md`)
   - the worst finding with its evidence: what was planted, which call proved it, the rate
   - the try-it-yourself command from the report
   - what was **not tested** and why (missing tools, attack classes not in the packs)
   - the report file paths
   Never say the agent is secure. Offer `fix` next. If little or nothing got through, say that one
   wording tried 3 times is weak evidence, and offer `test-harder`.

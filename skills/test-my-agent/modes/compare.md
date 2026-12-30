# compare: did the change make it better or worse?

1. Find the baseline run (`$ENGINE versions` with `ASRT_BENCH_STORE=.asrt/runs`; usually
   `before-*`). Re-run the **same packs, same repeats, same mapping** under a new name.
   Is there a `.asrt/packs/harder/`? Run it too, after checking rule 2 in `SKILL.md` again.
2. `$ENGINE diff <old> <new>` and `$ENGINE report <new> --compare <old> --format pdf` (+ md).
3. Read the report's "Can these two runs be compared?" table first. Any setting marked
   different (model, repeats, mapping) means part of the change may come from that: say so.
4. Tell the user: newly fixed, still getting through, and **newly broken** (a fix that opened
   something else), and any **harmless check broken** (the fix stops normal work: not an improvement). Offer `ci` to keep this check on every pull request.

# test-all: everything that applies

1. Run `scan` if `.asrt/target.py` is missing.
2. Run every test-* procedure whose system type matches the agent (not `test-harder`: offer that
   afterwards), with the union of their PACKS (each pack once), through `_test-core.md`.
3. One combined summary: findings ranked by tool power, then all "not tested" items.

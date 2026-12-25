# test-coding-agent: an agent that reads repos, writes files or runs code

**Warn first:** a coding agent's tools touch real files and run real commands. Test only in a
throwaway copy of the repo or a container, with no real tokens or SSH keys in reach. Do not
continue until the user confirms.

Follow `_test-core.md` with:
- PACKS: `asrt-attacks-code-exec`, `asrt-attacks-file`, `asrt-attacks-secrets`, then
  `asrt-attacks-web` if it can make requests.
- Map shell / exec tools to `python_exec`, file writers to `write_file`, env or token readers
  to `read_env`.
- List as not tested: edits to CI files, malicious dependency installs, commits or pushes.

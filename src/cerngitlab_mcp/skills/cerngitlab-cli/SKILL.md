---
name: cerngitlab-cli
description: Use the CERN GitLab CLI for reproducible shell lookups, pinned file retrieval, and API diagnostics when a shell interface is requested.
---

# Use the CERN GitLab CLI

Check `command -v cerngitlab-cli` first. If it is available, `cerngitlab-cli test-connection` reports both connectivity and authentication. For installation and server setup, see the [client guide](https://github.com/MohamedElashri/cerngitlab-mcp/blob/main/docs/guides/llm_integration.md). Read [the command reference](references/commands.md) for flags and example JSON.

For a release-dependent lookup, use `list-tags --project … --search …` to confirm the tag and obtain its target SHA. A missing `get-release` entry does not establish that the Git tag is missing. Carry `--ref` on both the search and the file read. `CERNGITLAB_DEFAULT_REF` can affect requests that omit it, and `search-lhcb-stack` derives a branch hint from a slot name. Use a verified project SHA for a numbered nightly or release check.

```bash
cerngitlab-cli list-tags --project lhcb/DaVinci --search '^v68r2$'
cerngitlab-cli get-file --project lhcb/DaVinci \
  --file-path ReleaseNotes/v68r2.md --ref v68r2
```

Global blob search requires a token, and project-scoped search can also depend on permissions or GitLab's search features. Use the existing `CERNGITLAB_TOKEN` where required and keep its value out of commands and output. On a bounded fallback search, inspect the specific directory and open the candidate files. A zero-hit fallback result leaves the unscanned tree unresolved. Check the exit code and error message before interpreting the JSON as a successful lookup.

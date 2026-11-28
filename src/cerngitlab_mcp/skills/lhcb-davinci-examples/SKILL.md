---
name: lhcb-davinci-examples
description: Find and compare Run 3 DaVinci options and tests in the user's release. Use for source-backed examples of lbexec, PyConf, DaVinci options, and input configuration.
---

# Find a matching DaVinci example

- Start in [lhcb/DaVinci](https://gitlab.cern.ch/lhcb/DaVinci) at the target tag or commit. Use `list_project_files` to find `DaVinciExamples`, `DaVinciTutorials`, and tests in that checkout. For a known API, use `search_code` with its exact symbol, for example `make_config` or `get_particles`, then inspect the source.
- Check the entry function and the accompanying YAML or test invocation together. Match the input process, data tier, simulation flag, input provenance, and conditions to the user's sample. A shipped example's test files and tags describe that example's sample.
- Trace the line or TES location from the configured input and compare the algorithms assembled by the options function. If examples use different input formats or releases, identify the difference before borrowing code.
- Return a permalink to the closest options module and its data options or test, the relevant lines, and which fields depend on the user's sample. For legacy data, route to the corresponding release documentation.

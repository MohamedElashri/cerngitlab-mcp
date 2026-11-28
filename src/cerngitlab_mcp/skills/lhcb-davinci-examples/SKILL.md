---
name: lhcb-davinci-examples
description: Match a Run 3 DaVinci example to an input sample by checking the release's QMTest invocation, YAML, and input reader together.
---

# Match DaVinci options to an input sample

- Start with the sample's input process, stream, simulation status, and release. In `lhcb/DaVinci`, check `DaVinciExamples/tests/qmtest/tupling.qms` for the relevant `.qmt` at that ref. The `args` and `options_yaml_fn` identify the entry function and companion YAML. `extra_options_yaml` and the validator establish which overrides and outputs the test actually checks. A docstring's `lbexec` command can omit test-only setup.
- Distinguish the example's TestFileDB key and options class from the user's input. Check whether the `.qmt` passes `--override-option-class=DaVinci.LbExec:TestOptions` before reusing a command with `testfiledb_key`. Use sample metadata to decide input files, raw format, process, stream, and conditions for the user's job. A line prefix alone leaves the process ambiguous, especially when an HLT2 line was written through TurboSpruce.
- Reconcile the YAML with the value passed to `PyConf.reading.get_particles`. When a TES location is disputed, use the release notes to resolve the LHCb dependency and check `PyConf/python/PyConf/reading.py` and `InputProcessTypes` there. Label the assumed input and give the expected ROOT tree when the validator checks one.

At `v68r2` the Spruce-data `.qmt` pairs the options function with `test_spruced_data.yaml`, uses `TestOptions`, and checks `B0Dspi_Tuple/DecayTree`. The YAML describes a `Spruce`/`b2oc` commissioning sample. Use this pair when inspecting that example, then map the assumptions to the user's dataset. [QMTest](https://gitlab.cern.ch/lhcb/DaVinci/-/blob/v68r2/DaVinciExamples/tests/qmtest/tupling.qms/test_davinci_tupling_from_spruce_data.qmt) · [Data options](https://gitlab.cern.ch/lhcb/DaVinci/-/blob/v68r2/DaVinciExamples/example_data/test_spruced_data.yaml)

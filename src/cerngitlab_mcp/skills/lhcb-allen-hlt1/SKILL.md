---
name: lhcb-allen-hlt1
description: Trace Run 3 Allen HLT1 sequences, trigger lines, and configured thresholds in a specific LHCb release.
---

# Trace an Allen HLT1 selection

1. Start in [lhcb/Allen](https://gitlab.cern.ch/lhcb/Allen) at the target ref. Browse `configuration/python/AllenSequences` to identify the sequence and search for the line name or algorithm name under `configuration/python`. Follow the configuration's imports and bindings.
2. Compare the algorithm's default properties with settings passed by the selected sequence or thresholds configuration. Verify units at the point of use. If the answer depends on the filter implementation, search the matching name in the device source and cite the predicate.
3. If a Moore or production configuration supplies the Allen sequence, inspect that configuration with its own verified ref. Establish that the sequence includes the line before making any production claim.
4. Cite the sequence, threshold assignment, and source predicate when relevant. Identify any choice that depends on the production configuration.

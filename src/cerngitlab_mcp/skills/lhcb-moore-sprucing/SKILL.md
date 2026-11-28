---
name: lhcb-moore-sprucing
description: Trace a Run 3 Sprucing line, stream, or persisted selection in Moore and check what that configuration makes available to offline jobs.
---

# Trace Sprucing output in Moore

- In [lhcb/Moore](https://gitlab.cern.ch/lhcb/Moore) at the relevant ref, look for the requested line in `Hlt/Hlt2Conf/python/Hlt2Conf/sprucing_settings` or search by line name. Layout varies across releases. Find the configuration that assembles the selected stream and trace its line builder.
- Identify whether the line consumes an HLT2 output, rebuilds candidates, or sets requirements on another decision. Check the persisted selection and any extra objects offline consumers need. Shared HLT2 and Sprucing code can expose the same builder under different configurations.
- Tie stream and persisted-content claims to the selected production configuration. Use matching sample metadata or an offline example to establish the actual DaVinci input process and TES path.
- Return the line name, stream, upstream dependencies, and supporting source links. Mark values that still depend on the production metadata.

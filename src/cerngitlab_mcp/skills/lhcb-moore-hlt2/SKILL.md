---
name: lhcb-moore-hlt2
description: Trace a Run 3 HLT2 selection line in Moore from its public name to its builder, registration, and release-specific menu.
---

# Trace a Moore HLT2 line

- Start in [lhcb/Moore](https://gitlab.cern.ch/lhcb/Moore) at the target ref. Search for the public line name and its distinctive suffix. In releases with the current layout, browse `Hlt/Hlt2Conf/python/Hlt2Conf/lines` and `Hlt/Hlt2Conf/python/Hlt2Conf/settings`.
- Open the line builder and follow the registration or menu entry into the relevant configuration. A builder in source establishes availability. Menu membership requires evidence in the applicable configuration, and actual production use requires the matching production or TCK record.
- Verify the final decision name, input makers, filters, prescale, and persistence settings where relevant. Check where defaults are overridden by the selected configuration. Trace shared factories only as far as needed to explain the requested selection.
- Cite the builder and menu or configuration separately. If the source alone cannot identify the active production menu, report which configuration identifier would resolve it.

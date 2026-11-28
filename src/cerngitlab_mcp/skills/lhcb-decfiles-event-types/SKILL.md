---
name: lhcb-decfiles-event-types
description: Find and explain an LHCb simulation event type or EvtGen decay file in the DecFiles version used by a sample.
---

# Find an LHCb DecFiles event type

- Use [lhcb-datapkg/Gen/DecFiles](https://gitlab.cern.ch/lhcb-datapkg/Gen/DecFiles) and the tag or branch corresponding to the sample's DecFiles package. Confirm its ref with `list_tags` or the sample's production metadata. The default branch does not establish the version used to generate a sample.
- Search for the exact event-type ID or decay descriptor. If code search is unavailable, search filenames or browse `dkfiles` for the decay name and verify the ID inside the file. Preserve the full numeric identifier when comparing related samples.
- Read the file at that ref. Extract the declared event type, descriptor, aliases, charge-conjugate handling, decay model, and generator cuts if present. Distinguish the file's stated generator selections from reconstruction and analysis cuts.
- Return the source link, exact ref, and relevant fields. If the user supplies only a nickname that matches several definitions, show the distinguishing IDs and ask for the production metadata needed to select the correct one.

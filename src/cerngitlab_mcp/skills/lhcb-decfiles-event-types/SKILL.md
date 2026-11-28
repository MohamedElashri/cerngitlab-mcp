---
name: lhcb-decfiles-event-types
description: Map an LHCb event-type ID to its versioned DecFiles source and distinguish the decay model, EvtGen directives, and effective generation cuts.
---

# Resolve an event type and its generation cuts

- Get the sample's DecFiles package version from its production metadata. Search `lhcb-datapkg/Gen/DecFiles` at that ref for the exact `EventType` header. The files under `dkfiles` are usually named by decay nickname. An event-type number can be absent from filename search even when its decay file is present. A generated `options/<event-type>.py` can also be absent from Git because the package generates these options. Read the `.dec` and any options supplied by the production when verifying cuts. [DecFiles contribution guide](https://gitlab.cern.ch/lhcb-datapkg/Gen/DecFiles/-/blob/1479ea8cdb2b3f0a9d88736e91f718b667c24ad0/CONTRIBUTING.md#testing-a-decay-file)
- Use the header to establish the ID and declared descriptor and cuts. Then inspect the active `Decay`/`Enddecay` blocks, aliases, `ChargeConj`/`CDecay` directives, and any generator options or extra filter configuration. Separate the written descriptor, EvtGen model and conjugation, and generation acceptance. To quote numeric cuts, follow the selected tool and its effective options in the matching Gauss release. A cut name alone leaves values unresolved.
- A sample's event-type ID and a repository default branch establish only a possible definition. If the package tag is missing, label any result as a source example. Compare candidate definitions by exact event-type ID.

For example, `11144001` is declared in `dkfiles/Bd_JpsiKst,mm=DecProdCut.dec` with the `DaughtersInLHCb` cut marker. The filename has no numeric ID and the marker alone gives no numerical acceptance. [Decay file](https://gitlab.cern.ch/lhcb-datapkg/Gen/DecFiles/-/blob/b19e4f8b724b02fdc7a641562fd5209c863cee3d/dkfiles/Bd_JpsiKst%2Cmm%3DDecProdCut.dec)

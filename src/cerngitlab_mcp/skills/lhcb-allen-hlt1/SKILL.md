---
name: lhcb-allen-hlt1
description: Trace the effective value of an Allen HLT1 cut through a selected sequence, threshold module, bindings, and, when available, a deployed TCK.
---

# Trace the effective Allen configuration

- Find the requested sequence in the invocation. `Moore.production:hlt1` passes `--sequence` to Allen in releases with that entry point. Read `configuration/python/AllenSequences/<sequence>.py` at the Allen ref, then check `setup_hlt1_node` and the line maker. A switch such as `enableDownstream` or the tracking mode can change which algorithms the sequence builds.
- Follow `get_thresholds("<name>")` to `configuration/python/AllenConf/thresholds/<name>.py`. Then check how `AllenConf/HLT1.py` passes that field to the line maker and which property the actual predicate uses. A threshold name, a separate `.bind(...)`, and a C++ default can describe different layers. Verify the units and comparison where the property is applied.
- For a deployed configuration, use the supplied Allen TCK and the matching repository or configuration dump. `Rec/Allen/python/Allen/tck.py` provides `sequence_from_git` and the scheduler-to-sequence conversion. Check the selected algorithm and its configured properties. Without the matching TCK artifacts, report what the checked source sequence configures and leave deployment attribution open.

For `Allen/v9r3`, `hlt1_pp_default` selects `forward_then_matching_and_downstream_with_parkf_tuned_mu5p3_1200kHz`, enables downstream reconstruction, and binds the matching ghost killer separately. The threshold module sets `TrackMVA_maxGhostProb` to `0.8`. Follow its hand-off to the TrackMVA line before discussing the cut. [Sequence](https://gitlab.cern.ch/lhcb/Allen/-/blob/v9r3/configuration/python/AllenSequences/hlt1_pp_default.py) · [Threshold module](https://gitlab.cern.ch/lhcb/Allen/-/blob/v9r3/configuration/python/AllenConf/thresholds/forward_then_matching_and_downstream_with_parkf_tuned_mu5p3_1200kHz.py) · [TCK reader](https://gitlab.cern.ch/lhcb/Allen/-/blob/v9r3/Rec/Allen/python/Allen/tck.py#L316)

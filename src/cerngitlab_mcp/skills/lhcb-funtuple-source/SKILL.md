---
name: lhcb-funtuple-source
description: Diagnose missing, renamed, or conflicting FunTuple branches and trace ThOr functors and their input handles at the user's release.
---

# Trace FunTuple wiring and branch names

For a missing branch, start with `Phys/FunTuple/python/FunTuple/common_util.py` and `functions.py` in the user's DaVinci release. Check the wrapper type and the actual `fields`, `variables`, and `event_variables`. In `v68r2`, `conduct_checks_and_transform` drops a field that receives neither field-specific variables nor `ALL` variables. Field-specific names win on collisions with `ALL`, and array counters contributed by `ALL` gain a field prefix. Expected branch names and array counters should follow the transformation. Check the equivalent code if the release differs. [Field transformations](https://gitlab.cern.ch/lhcb/DaVinci/-/blob/v68r2/Phys/FunTuple/python/FunTuple/common_util.py#L192)

For unexpected event columns or ODIN requirements, inspect the wrapper before looking at the user collection. In `v68r2`, `_FunTuple_Base` enables automatic `RUNNUMBER` and `EVENTNUMBER` by default through `get_odin()` and passes event functors to the backend as `void_thor_functors`. Verify the user's wrapper and `store_run_event_numbers` setting before attributing those branches to `EventInfo`. [Tuple wrapper](https://gitlab.cern.ch/lhcb/DaVinci/-/blob/v68r2/Phys/FunTuple/python/FunTuple/functions.py#L22)

For a ThOr or relation error, trace the exported collection in `functorcollections.py` through its handles and helper functors. In the release's Rec dependency, look under `Phys/FunctorCore/python/Functors` for the Python API and `Phys/FunctorCore/include/Functors` for the C++ implementation. Check the argument type, relation producer, and missing-value or optional handling where the chain uses them. Cite the release-specific definition and the matching test or example. Mark output inferred from source separately from output inspected after execution.

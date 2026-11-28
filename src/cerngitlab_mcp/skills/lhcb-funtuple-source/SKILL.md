---
name: lhcb-funtuple-source
description: Trace a Run 3 FunTuple API, FunctorCollection, or ThOr functor to its definition and tested usage in a specific LHCb release.
---

# Trace FunTuple and functor definitions

1. In [lhcb/DaVinci](https://gitlab.cern.ch/lhcb/DaVinci), find the wrapper or collection under `Phys/FunTuple` at the user's release ref. Search for the exact name. When code search is unavailable, browse `Phys/FunTuple/python` and `Phys/FunTuple/tests` at the same ref.
2. Find a corresponding use in DaVinci's tupling examples or tests. Check the wrapper type, candidate input, field binding, and whether the collection belongs under candidate variables or event variables.
3. If the wrapper imports a functor from another project, follow the import and verify the dependency's own ref. Distinguish the Python factory signature from the underlying functor's accepted inputs and return type. Check relation tables, event-level data handles, or other required inputs when the definition depends on them.
4. Cite the definition and same-release test or example. State the verified signature and any input requirements. Flag behaviour that could only be established by running an example.

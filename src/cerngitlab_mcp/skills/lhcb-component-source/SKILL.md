---
name: lhcb-component-source
description: Resolve a generated PyConf or Gaudi configurable to its registered C++ component and trace the effective property across release dependencies.
---

# Resolve generated configurables and properties

When a symbol is imported from `PyConf.Algorithms` or `PyConf.Tools`, check `PyConf/python/PyConf/Algorithms.py` and `importers.py` in the pinned LHCb dependency. These modules provide generated Gaudi configurables through an importer. For the implementation, search the component ID for `DECLARE_COMPONENT_WITH_ID` and check `DECLARE_COMPONENT` when the name matches the C++ type. In namespaces and template specializations, the registration string can be the only literal match. [PyConf importer](https://gitlab.cern.ch/lhcb/LHCb/-/blob/0f059b47d9632ed8b3013f9edae5861eb1b00946/PyConf/python/PyConf/importers.py#L45)

When tracing a property, follow the user or application wrapper's named arguments and `.bind(...)` calls into the registered algorithm or tool. Check the property initializer and any later override on that data path. Trace a ThOr grammar symbol through the release's Rec/FunctorCore dependency where appropriate. A local symbol match without the application and dependency refs leaves version-specific behaviour unresolved.

In `DaVinci/v68r2`, `FunTuple.functions` imports `FunTupleBase_Particles` from the generated PyConf namespace. The registration, in DaVinci's own `Phys/FunTuple/src/FunTuple.cpp`, identifies `FunTupleBase<LHCb::Particle::Range>` under that ID. Looking only for a hand-written class named `FunTupleBase_Particles` misses the definition. [Python wrapper](https://gitlab.cern.ch/lhcb/DaVinci/-/blob/v68r2/Phys/FunTuple/python/FunTuple/functions.py#L12) · [C++ registration](https://gitlab.cern.ch/lhcb/DaVinci/-/blob/v68r2/Phys/FunTuple/src/FunTuple.cpp#L873)

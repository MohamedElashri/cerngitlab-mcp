---
name: lhcb-component-source
description: Find the owning LHCb or Gaudi project and trace a PyConf wrapper, Gaudi component, or ThOr implementation across versioned source repositories.
---

# Trace an LHCb software component

- Start with the exact import, generated configurable name, C++ type, or property name. Search in the application where it is used and then the likely owning package. [lhcb/LHCb](https://gitlab.cern.ch/lhcb/LHCb) contains common framework and event-data components. [lhcb/Rec](https://gitlab.cern.ch/lhcb/Rec) contains reconstruction components, and [lhcb/Lbcom](https://gitlab.cern.ch/lhcb/Lbcom) contains application-shared components. Check the repository and package at the target ref before assigning ownership.
- Follow imports, package dependencies, and C++ component registration back to the implementation. A configured Python property can come from generated bindings. For a property question, inspect its implementation default and the application's override.
- Resolve each dependency's ref from the target release or checkout. Compare a same-release caller or test with the definition to establish input/output types and data dependencies.
- Return a short chain of project, ref, path, and symbol from usage to implementation. Distinguish examples on a development branch from evidence for the target release.

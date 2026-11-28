# Project and ref guide

| Starting point | What to look for |
| --- | --- |
| [DaVinci](https://gitlab.cern.ch/lhcb/DaVinci) | Offline analysis configuration, FunTuple, tests and examples |
| [Moore](https://gitlab.cern.ch/lhcb/Moore) | High-level trigger and Sprucing configuration, line builders and menus |
| [Allen](https://gitlab.cern.ch/lhcb/Allen) | HLT1 sequences, configuration and device algorithms |
| [LHCb](https://gitlab.cern.ch/lhcb/LHCb), [Rec](https://gitlab.cern.ch/lhcb/Rec), [Lbcom](https://gitlab.cern.ch/lhcb/Lbcom) | Shared framework, event data, reconstruction and application-shared packages |
| [Gauss](https://gitlab.cern.ch/lhcb/Gauss), [DecFiles](https://gitlab.cern.ch/lhcb-datapkg/Gen/DecFiles) | Simulation application and the separately versioned event-type and decay-file package |

Ask for the application release or named nightly slot and build ID when exact provenance matters. For a release, verify the dependency's own tag or commit against source or release metadata. For a nightly, prefer the project's recorded checkout commit from the build report. A branch tip can move after the job was built.

For a reproducible citation, record the project namespace, file path and verified commit SHA, and include a line link where the relevant range is known.

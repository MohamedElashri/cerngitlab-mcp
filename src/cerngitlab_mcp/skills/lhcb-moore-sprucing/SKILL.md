---
name: lhcb-moore-sprucing
description: Resolve the stream and input process for a Run 3 Sprucing bookkeeping path or trace a line through the tagged production configuration.
---

# Resolve Sprucing output for a dataset

Start from the bookkeeping path or production request. [SprucingConfig](https://gitlab.cern.ch/lhcb-datapkg/SprucingConfig) holds the production Python and the bookkeeping-keyed line maps. Moore's `Sprucing_production_pp.py` is a living settings file and explicitly points production lookups to the data package. [Moore settings note](https://gitlab.cern.ch/lhcb/Moore/-/blob/e271df4b2aae170e8caa58dcec208d9f22a01327/Hlt/Hlt2Conf/python/Hlt2Conf/sprucing_settings/Sprucing_production_pp.py#L11)

1. Drop `/LHCb` and the `Real Data` segment from the bookkeeping prefix. Under `line_configs/` keep the campaign, beam and polarity, exact Sprucing pass, and numeric event type. Ignore the final file type when locating the directory. Read `metadata.yaml` for `Moore`, `input_process`, and conditions and read `streams.json` for the exact line-to-stream match. TurboSpruce maps can contain `Hlt2…` line names. Use the recorded `input_process` even when the name starts with `Hlt2`. [Layout and stream maps](https://gitlab.cern.ch/lhcb-datapkg/SprucingConfig/-/blob/afb80ca7fd2c8c2e3f982b17ad22ded9a724167b/line_configs/README.md)
2. Treat pass suffixes, polarity, and event type as part of the identity. If the directory is absent, list the immediate parent and report the alternatives. Use the production request and run range to disambiguate shared bookkeeping paths. A stream map describes configured output. The data sample and job output establish what is present in a particular file.
3. For persistence details beyond membership, use the request's SprucingConfig tag, Moore release, Python entry function, and arguments. Trace any pass-through or exclusive line to the relevant input decision, writer, and persistence options. A test or living configuration can help locate the implementation when the production request is unavailable.

### Checked example

`Collision26/Beam6800GeV-VeloClosed-MagDown/Sprucing26c2a/94000000` records `TurboSpruce` and Moore `v58r14p1`. Its stream map lists `Hlt2B2OC_BcToD0Dp_D0ToHH_DpToHHH` under `b2oc`. The adjacent `Sprucing26c2` directory has `90000000` instead. The `a` suffix changes the record. [Metadata](https://gitlab.cern.ch/lhcb-datapkg/SprucingConfig/-/blob/afb80ca7fd2c8c2e3f982b17ad22ded9a724167b/line_configs/Collision26/Beam6800GeV-VeloClosed-MagDown/Sprucing26c2a/94000000/metadata.yaml) · [Streams](https://gitlab.cern.ch/lhcb-datapkg/SprucingConfig/-/blob/afb80ca7fd2c8c2e3f982b17ad22ded9a724167b/line_configs/Collision26/Beam6800GeV-VeloClosed-MagDown/Sprucing26c2a/94000000/streams.json)

---
name: lhcb-stack-source
description: Resolve the exact LHCb Git tree for a numbered nightly, nightly merge-request build, or released dependency before comparing source.
---

# Resolve an LHCb build to its source

For a named slot, read [the nightly and release provenance guide](references/projects.md). Use the numbered Nightlies API record to obtain `config.projects[]` and `checkout.projects`. Match the project's repository URL, pinned base commit, ordered merge requests, and overrides before reading code. A build can succeed with additional merge-request changes that the base GitLab commit cannot show.

`search_lhcb_stack` only uses the latest record to discover project names on one platform and can substitute the slot-derived branch or a default ref. Use it for leads when exact provenance is unnecessary. For exact reads, pass the verified SHA directly to the GitLab calls.

For a released application, read `ReleaseNotes/<tag>.md` or the release manifest and confirm each dependency's own tag. For example, DaVinci `v68r2` declares `Moore/v60r3` and `Rec/v41r3` in its release notes. Its `lhcbproject.yml` gives dependency names. When only a dependency name is available, leave the version unresolved until the release metadata or checkout identifies it. [DaVinci v68r2 release notes](https://gitlab.cern.ch/lhcb/DaVinci/-/blob/v68r2/ReleaseNotes/v68r2.md)

Record project, build or release, source pin, and any remaining checkout uncertainty. Keep platform-specific build and test success separate from shared source provenance.

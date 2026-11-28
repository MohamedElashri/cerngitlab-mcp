---
name: lhcb-stack-source
description: Find LHCb source that matches a released application or named nightly stack. Use when a release, slot, branch, or dependency version changes which code the user needs.
---

# Resolve the LHCb source version

1. Identify the application, the target release or nightly slot and build, and the component being investigated. If the request mentions several releases, preserve each as a separate source context.
2. Use `list_tags` and `get_release` on the application project for a release. Inspect its build configuration or release metadata for the dependent project version. Application tags are project-specific. A stack can contain different refs for different repositories.
3. For a named nightly slot, use `search_lhcb_stack` with an explicit project. Its resolver suggests a branch based on the slot name and can fall back to the project default. Treat results as leads. Verify the project ref or commit against the relevant nightly report or user checkout before calling it an exact match.
4. Pass the verified ref to `list_project_files` and `get_file_content`. Prefer commit SHAs when citing reproducible results. If only a default-branch example is available, label its provenance and identify the release-specific question that remains open.

Read [the project and ref guide](references/projects.md) when deciding which repository owns the code or which evidence can establish a dependency ref.

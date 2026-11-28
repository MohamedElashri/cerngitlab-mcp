---
name: cerngitlab
description: Diagnose incomplete CERN GitLab code searches and ambiguous source refs, especially zero matches, access failures, and disputed commit links.
---

# Diagnose CERN GitLab source lookups

- When a project search reports `Fallback search`, the server scanned a bounded subset of the tree and returns at most the first match per file. A zero-hit result leaves other paths unchecked. If the response includes `Could not list repository files`, investigate the ref or access error before drawing a conclusion. Browse a specific package with `list_project_files` and open likely files. The tree tool returns a single page of up to 100 entries. An exactly full page calls for narrower subdirectories or another source for pagination.
- `scope="filenames"` locates paths. A symbol or an event-type number embedded in a file requires a content check. Private projects and code search may require authentication even when a public project's tree is readable. Report the access boundary if it prevents verification.
- Carry an explicit ref on search, tree, and file requests. With an omitted ref, server configuration can supply a default; the project's current default may also differ from the user's target. The `last_commit_id` in `get_file_content` identifies the last change to that file. Cite the verified tag target or checkout SHA to show that multiple files came from the same source tree.

For command-line access, use the packaged `cerngitlab-cli` skill.

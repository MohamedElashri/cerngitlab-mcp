# Changelog

All notable changes to this project will be documented in this file.

## [0.5.0] - 2026-11-28

### Added

- Pilot the MCP Skills extension on protocol `2026-07-28` over stdio and
  authenticated HTTP. Compatible clients can discover skills and read their
  instructions and supporting files using SHA-256 manifests.
- Bundle ten skills with the Python package. The two CERN GitLab skills cover
  the connected MCP tools and the CLI. The eight LHCb skills cover versioned
  source lookup, DaVinci, FunTuple, Moore HLT2 and Sprucing, Allen HLT1,
  DecFiles, and component tracing.
- Resolve LHCb nightly source from numbered build records and distinguish
  the pinned base commit from merge requests and checkout overrides.
- Trace Moore and Allen trigger settings, and use the Sprucing production
  stream map to resolve the input process and stream for a bookkeeping path.
- Check DaVinci QMTest invocations and FunTuple branch transformations, and
  trace generated configurables and simulation event types to versioned
  source. The updated skills include worked cases backed by CERN sources.
- Diagnose bounded GitLab searches and ref ambiguity. Load the CLI command
  reference on demand.
- Document pilot setup for Claude Code and VS Code Copilot. Legacy MCP
  clients continue to use all 15 GitLab tools.

### Changed

- Update the locked Pydantic and Ruff versions to 2.14.4 and 0.17.6,
  respectively, and pin the setup-uv action to 10.4.0.

### Tests

- Cover skill discovery, direct lookup, resource integrity, unknown URIs,
  and modern and legacy protocol compatibility.

## [0.4.1] - 2026-11-14

### Changed
- Refreshed all runtime and development dependencies in `uv.lock`, including
  FastAPI, Pydantic, pydantic-settings, Click, AnyIO, pytest-asyncio, Ruff,
  and aiofiles type stubs, and raised applicable direct dependency floors.
- Retained Python 3.10 support with compatible FastAPI and pydantic-settings
  versions; Python 3.11 and newer use their latest releases.
- Updated the uv build backend to 0.13.8, the Ruff pre-commit hooks to 0.17.5,
  and the GitHub release action to 3.0.4.

### Tests
- Mocked the missing-project CLI test so it verifies the error response
  without making a real network request to a placeholder host.

## [0.4.0] - 2026-10-31

### Changed
- Updated MCP SDK to 2.3.0 and refreshed all runtime/development dependency
  floors and the lockfile, retaining Python 3.10 support with compatible
  dependency versions where newer releases require Python 3.11.
- Updated the uv build backend, pre-commit hooks, and GitHub Actions pins;
  switched Dependabot to the uv ecosystem so it maintains `uv.lock`.
- Expanded server instructions for tool search and repository workflows;
  all tools explicitly declare read-only, non-destructive, idempotent,
  open-world behavior. Discovery carries a five-minute private cache hint.
- Added optional inclusive line ranges to `get_file_content` without changing
  its default full-file output.
- Added practical MCP client setup instructions and ready-to-edit configurations
  for Codex, Claude Code/Desktop, VS Code, Copilot CLI, Cursor, Zed,
  Antigravity, Qwen Code, Pi/OMP, OpenCode, Cline, Roo Code, and Continue.

### Fixed
- GitLab API and business validation failures now return model-visible
  `isError` tool results, as specified by MCP, instead of protocol errors.
- Stdio startup no longer waits on a network connectivity check.
- Server identity now reports the package version consistently.
- HTTP authentication includes protected resource metadata and bearer
  challenges. Missing GitLab authorization returns 403 on `/mcp`.
- Corrected per-user SDK task-group ownership, concurrent session creation,
  shutdown cleanup, and replacement of clients after token rotation.
- HTTP Host/Origin validation uses the configured public origin. CORS no
  longer allows arbitrary origins with credentials.
- OAuth state is now opaque, expiring, server-verified, and single-use;
  exchanges use PKCE S256. Fixed timezone handling and signing-key selection
  for CERN JWTs. Escaped OAuth callback errors in HTML.
- GitLab API requests use bearer authentication for both OAuth tokens and PATs.
- CI installs locked dependencies and uses a defined Python version for
  the build job. Its test matrix explicitly selects each interpreter rather
  than allowing `.python-version` to select Python 3.13 for every job.

### Tests
- Added modern/legacy stdio and authenticated HTTP protocol checks, tool
  annotations and caching assertions, file ranges, session rotation/isolation,
  and OAuth PKCE/state/JWT signing-key regression coverage.


## [0.3.1] - 2026-10-03

### Changed
- **Git-Style Content-Based Binary Detection**: Replaced the fragile extension allowlist (`_TEXT_EXTENSIONS`) and legacy MIME-type guessing in `get_file_content` with standard Git-style binary detection:
  - Files are treated as text candidates by default.
  - Fast-path rejection for unambiguous binary extensions (`.root`, `.png`, `.zip`, `.so`, `.onnx`, etc.).
  - Content sniffing on decoded bytes: files containing NUL characters (`\x00`) in the first 8,000 bytes or failing UTF-8 decoding are flagged as binary.
  - Source code files across all languages (e.g. `.cu`, `.cuh`, `.cuda`, `.zig`, `.nim`, etc.) are now fully fetched without requiring hardcoded extension allowlists.

### Fixed
- **CUDA Source Files**: Fixed an issue where CUDA source files (`.cu`) were classified as binary (`application/cu-seeme`) by `mimetypes` and could not be fetched whole.
- **Syntax Highlighting**: Added syntax highlighting hints for CUDA (`.cu`, `.cuh`, `.cuda`).
- **Code Search Fallback**: Added CUDA extensions (`.cu`, `.cuh`, `.cuda`) to `search_code` fallback text extensions.
- **Issue Search**: Added `id` and `iid` fields to `search_issues` response items so clients can reference issues by their project issue number.

## [0.3.0] - 2026-08-25

### Added
- **MCP Protocol 2026-07-28 Support**: Migrated the server to MCP Python SDK
  v2 (`mcp>=2.1,<3`). The server now speaks the stateless `2026-07-28`
  protocol revision while remaining backward compatible with clients using
  the `initialize` handshake (`2025-11-25` and earlier).
- **High-Level Server API**: Replaced the low-level `mcp.server.Server`
  handler wiring with the SDK's decorator-based `MCPServer`. Tool input and
  output schemas are generated from typed Python signatures.
- **Tool Annotations**: All tools now advertise read-only hints
  (`readOnlyHint`) and, for search tools, open-world hints
  (`openWorldHint`) per the 2025-11-25+ specification.
- **Structured Tool Output**: Tools declare output schemas; results are
  returned as structured content alongside text.
- **Proper MCP Streamable HTTP Endpoint**: HTTP mode now serves a real MCP
  endpoint at `/mcp` (Streamable HTTP, stateless mode) authenticated via
  CERN SSO bearer tokens. Per-user isolated MCP server instances are
  created per session. Previously HTTP mode exposed only a custom REST
  API that no standard MCP client could connect to.
- **Server Metadata**: The server now reports title, description,
  instructions, and version through `serverInfo`.
- **JSON-RPC Error Mapping**: GitLab errors and invalid arguments surface
  as protocol-level JSON-RPC errors instead of `isError` text payloads.

### Changed
- **Dependency**: `mcp>=2.1,<3` (was `mcp>=1.0.0`). The v2 line replaces
  `httpx-sse` with `httpx2` internally and adds `opentelemetry-api`,
  `truststore`, and the exact-pinned `mcp-types` package.
- **Legacy REST endpoints** (`/tools`, `/oauth/*`, `/session`) are retained
  for backward compatibility alongside the new `/mcp` endpoint.
- Dev dependency: added `types-aiofiles`.

## [0.2.1] - 2026-08-02

### Changed
- **Dependency** security updates to MCP SDK dependency

## [0.2.0] - 2026-07-30

### Added
- **Branch Discovery**: Added the `list_branches` MCP tool and `list-branches`
  CLI command for listing or filtering repository branches, including commit,
  protection, merge, and default-branch metadata.
- **Branch-Aware Repository Workflows**: Branch names returned by
  `list_branches` can be passed through the existing `ref` parameter to browse
  files, retrieve file or README content, search code, and inspect a project.
- **CERN SSO OAuth Authentication**: HTTP mode now authenticates users via CERN Single Sign-On (SSO) + GitLab OAuth, replacing the demo environment-variable auth system
  - `OAuthService`: Validates incoming CERN SSO JWT tokens against CERN's JWKS endpoint and orchestrates the GitLab OAuth authorization code flow
  - `SessionStore`: File-backed, per-user OAuth token cache stored under `CERNGITLAB_SESSION_STORAGE_PATH` (default `/tmp/cerngitlab/sessions`)
  - Automatic periodic cleanup of expired sessions (every hour)
  - CERN SSO JWKS response cached for 1 hour to reduce external calls
- **New HTTP API Endpoints**:
  - `GET /oauth/authorize` — Begin or check the OAuth flow for a CERN SSO bearer token
  - `GET /oauth/callback` — Receive the GitLab OAuth authorization code and store the resulting token
  - `DELETE /session` — Revoke the current user's OAuth session
  - `GET /admin/sessions` — List all active sessions (admin use)
- **New Configuration Variables** (all prefixed `CERNGITLAB_`):
  - `CERN_CLIENT_ID` — CERN SSO OAuth client ID
  - `GITLAB_OAUTH_CLIENT_ID` — GitLab OAuth application client ID
  - `GITLAB_OAUTH_CLIENT_SECRET` — GitLab OAuth application client secret
  - `SERVER_BASE_URL` — Public base URL of this server (used for OAuth callback redirect)
  - `SESSION_STORAGE_PATH` — Directory for persisting OAuth session files (default `/tmp/cerngitlab/sessions`)
  - `HOST` — HTTP server bind address (default `0.0.0.0`)
  - `PORT` — HTTP server bind port (default `8000`)
- **New Dependencies**: `PyJWT>=2.8.0` and `aiofiles>=23.0.0`
- **`examples/oauth_server.py`**: Reference startup script demonstrating environment variable configuration for CERN SSO mode

### Changed
- **Code Search Fallback**: Project-scoped fallback search now applies the
  requested branch/tag to both repository tree listing and every file fetch.
  Previously, fallback file reads always used `HEAD`.
- **HTTP Transport** (`transports/http.py`): Replaced the demo API-key auth system with full CERN SSO + GitLab OAuth. Users now authenticate with their real CERN SSO token; GitLab enforces all permissions natively.
- **`McpRequest` / `McpResponse`**: Extracted from `transports/http.py` into a shared `models.py` module for reuse across transports.
- **`exceptions.py`**: Added `AuthorizationRequiredError` to signal when a user needs to complete the GitLab OAuth flow.

### Security
- Session files are written with `0o600` permissions (owner-read-only).
- OAuth `state` parameter is a signed, time-limited token (10-minute window) to prevent CSRF.
- No GitLab tokens are ever returned in API responses or admin listings.

## [0.1.7] - 2026-04-01

### Added
- **Dual-Mode Architecture**: Implemented support for both stdio (single-user) and HTTP (multi-user) modes
  - `--mode stdio|http|auto` CLI option for mode selection
  - Auto-detection based on environment variables (`CERNGITLAB_HTTP_MODE`, `CERNGITLAB_HOST`, `CERNGITLAB_PORT`)
  - Dedicated entry points: `cerngitlab-mcp-stdio` and `cerngitlab-mcp-http`
- **HTTP Multi-User Mode**: New FastAPI-based HTTP transport for centralized deployments
  - RESTful API endpoints: `/tools`, `/tools/{tool_name}`, `/mcp`, `/health`
  - User session isolation with per-user GitLab clients and settings
  - Demo authentication system via environment variables (`CERNGITLAB_DEMO_USER_*`)
  - CORS support for web-based integrations
- **Transport Layer Abstraction**: Refactored architecture with clean separation of concerns
  - `McpServerCore`: Transport-agnostic core logic
  - `StdioTransport`: Single-user stdio mode (maintains backward compatibility)
  - `HttpTransport`: Multi-user HTTP mode with session management

### Changed
- **Server Architecture**: Extracted core logic from transport concerns for better maintainability
- **Configuration**: Added HTTP-specific environment variables for multi-user deployments
- **Dependencies**: Added FastAPI and uvicorn for HTTP mode support

### Technical Details
- **Backward Compatibility**: 100% compatible with existing stdio-based deployments
- **Session Management**: Automatic user session creation, isolation, and cleanup in HTTP mode
- **Error Handling**: Improved error handling across both transport modes

## [0.1.6] - 2026-03-11

### Added
- **`cerngitlab-cli` Command-Line Interface**: Added a CLI tool for users to use the same tools provided by `cerngitlab-mcp` directly from the terminal. It can be used + the `SKILLS.md` file for skill + cli workflow.

## [0.1.5] - 2026-03-05

### Added
- **`search_lhcb_stack` Tool**: Added a dedicated tool for searching code across `LHCb` software stacks (e.g., 'sim11'). Automatically resolves the correct Git references for projects in that stack using the nightly API, so users no longer need to manually find and provide `ref` parameters.
- **Stack Resolver**: Implemented internal API client to resolve `LHCb` nightly stack properties. Includes automatic fallback if the API is down.

## [0.1.4] - 2026-03-04

### Added
- **Branch/Tag Filtering**: Added support for restricting code searches to specific Git branches or tags via the `CERNGITLAB_DEFAULT_REF` environment variable and the `ref` parameter in the `search_code` tool.

### Changed
- **Configuration Option**: New `CERNGITLAB_DEFAULT_REF` environment variable allows setting a default branch or tag for all code searches. When empty (default), searches across all branches.
- **Tool Parameter**: `search_code` tool now accepts an optional `ref` parameter to override the default branch/tag on a per-search basis.

## [0.1.3] - 2026-02-17

### Breaking Changes
- **Tool Renames**: Renamed several tools to align with GitLab terminology:
    - `search_repositories` -> `search_projects`
    - `get_repository_info` -> `get_project_info`
    - `list_repository_files` -> `list_project_files`
    - `get_repository_readme` -> `get_project_readme`

### Documentation
- Updated README and docs to reflect the new tool names.

## [0.1.2] - 2026-02-17

### Added
- **`inspect_project` Tool**: Consolidated analysis tool that detects build systems, parses dependencies (Python, C++, Fortran), and analyzes CI/CD configuration. Replaces `analyze_dependencies`, `get_build_config`, and `get_ci_config`.
- **`search_issues` Tool**: Start searching for issues and discussions in GitLab projects to find usage examples and solutions.
- **Pagination Support**: Added `page` and `per_page` parameters to `search_code` tool.

### Changed
- **`search_code` Performance**: Parallelized the fallback search mechanism (used when advanced search is unavailable) to significantly improve performance on large repositories.
- **Documentation**: Updated README with new tool usage examples and descriptions.

### Removed
- `analyze_dependencies` tool (merged into `inspect_project`).
- `get_build_config` tool (merged into `inspect_project`).
- `get_ci_config` tool (merged into `inspect_project`).

## [0.1.1] - 2026-02-10

### Changed
- Changed minimum Python version to 3.10 from 3.14


### Removed
- Removed unused imports


## [0.1.0] - 2026-02-07

### Added
- Initial release of `cerngitlab-mcp` server.
- Basic tools for repository search, file retrieval, and documentation access.

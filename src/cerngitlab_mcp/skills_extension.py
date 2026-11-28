"""Serve bundled Agent Skills through the MCP Skills extension (SEP-2640)."""

from hashlib import sha256
from importlib.resources import files
from typing import Any

import yaml
from mcp.server import ServerRequestContext
from mcp.server.extension import Extension, MethodBinding, ResourceBinding
from mcp.server.mcpserver.resources.types import TextResource
from mcp.shared.exceptions import MCPError
from mcp.types import INVALID_PARAMS, PaginatedRequestParams, RequestParams


_CACHE_HINT = {"ttlMs": 300_000, "cacheScope": "private"}


class GetSkillParams(RequestParams):
    uri: str


class BundledSkills(Extension):
    """Publish an immutable catalog from the installed package."""

    identifier = "io.modelcontextprotocol/skills"

    def __init__(self, protocol_version: str) -> None:
        self._protocol_versions = frozenset({protocol_version})
        self._skills: dict[str, dict[str, Any]] = {}
        self._resources: list[ResourceBinding] = []

        root = files("cerngitlab_mcp").joinpath("skills")
        for directory in sorted(root.iterdir(), key=lambda item: item.name):
            if not directory.is_dir():
                continue

            skill_uri = f"skill://{directory.name}/SKILL.md"
            entrypoint = directory.joinpath("SKILL.md")
            skill_bytes = entrypoint.read_bytes()
            opening, _, contents = (
                skill_bytes.decode("utf-8").replace("\r\n", "\n").partition("\n")
            )
            header, closing, _ = contents.partition("\n---\n")
            frontmatter = (
                yaml.safe_load(header) if opening == "---" and closing else None
            )
            if (
                not isinstance(frontmatter, dict)
                or frontmatter.get("name") != directory.name
                or not isinstance(frontmatter.get("description"), str)
                or not frontmatter["description"].strip()
            ):
                raise ValueError(f"Invalid skill frontmatter in {skill_uri}")

            manifest = [self._add_file(skill_uri, skill_bytes)]
            references = directory.joinpath("references")
            if references.is_dir():
                for reference in sorted(
                    references.iterdir(), key=lambda item: item.name
                ):
                    if reference.is_file() and reference.name.endswith(".md"):
                        uri = f"skill://{directory.name}/references/{reference.name}"
                        manifest.append(self._add_file(uri, reference.read_bytes()))

            self._skills[skill_uri] = {
                "uri": skill_uri,
                "frontmatter": frontmatter,
                "resources": manifest,
            }

    def _add_file(self, uri: str, data: bytes) -> dict[str, str | int]:
        self._resources.append(
            ResourceBinding(
                TextResource(
                    uri=uri,
                    name=uri.removeprefix("skill://"),
                    mime_type="text/markdown",
                    text=data.decode("utf-8"),
                )
            )
        )
        return {
            "uri": uri,
            "digest": f"sha256:{sha256(data).hexdigest()}",
            "size": len(data),
        }

    def resources(self) -> list[ResourceBinding]:
        return self._resources

    def methods(self) -> tuple[MethodBinding, MethodBinding]:
        # Switch to the SDK's Skills provider when it is available in a release.
        return (
            MethodBinding(
                "skills/list",
                PaginatedRequestParams,
                self._list,
                self._protocol_versions,
            ),
            MethodBinding(
                "skills/get", GetSkillParams, self._get, self._protocol_versions
            ),
        )

    async def _list(
        self, _ctx: ServerRequestContext[Any, Any], params: PaginatedRequestParams
    ) -> dict[str, Any]:
        if params.cursor is not None:
            raise MCPError(INVALID_PARAMS, "The skill catalog has no further pages")
        return {"skills": list(self._skills.values()), **_CACHE_HINT}

    async def _get(
        self, _ctx: ServerRequestContext[Any, Any], params: GetSkillParams
    ) -> dict[str, Any]:
        skill = self._skills.get(params.uri)
        if skill is None:
            raise MCPError(INVALID_PARAMS, "Unknown skill URI")
        return {"skill": skill, **_CACHE_HINT}

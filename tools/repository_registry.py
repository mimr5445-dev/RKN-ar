"""Validate and query independent indexes listed in a repository registry.

The registry contains repository metadata only; it never copies another
repository's content into RKN-ar.  A checkout is required for each entry so that
its index can be rebuilt and verified from that repository's own Git objects.

Commands (run from any directory):
    python3 -m tools.repository_registry validate --check-indexes
    python3 -m tools.repository_registry build --repository RKN-ar
    python3 -m tools.repository_registry query "الذكاء الاصطناعي"
    python3 -m tools.repository_registry query "راكان" --repository RKN-ar

Relative ``local_checkout`` values are resolved relative to the registry file.
Use absolute paths for checkouts outside the registry repository.
"""
from __future__ import annotations

import argparse
import copy
import json
import subprocess
import sys
from pathlib import Path, PurePosixPath
from typing import Any

from .knowledge_index import build_index, search_index
from .rkn_common import REPOSITORY_ROOT, load_json, write_json_atomic


DEFAULT_REGISTRY = "docs/repository-registry.json"
REQUIRED_FIELDS = (
    "name",
    "github_url",
    "default_branch",
    "purpose",
    "sections",
    "agent_guide",
    "catalog",
    "index",
    "local_checkout",
)


class RegistryError(ValueError):
    """A registry or checkout does not satisfy the registry contract."""


def _relative_path(value: Any, field: str, entry_name: str) -> str:
    if not isinstance(value, str) or not value or value.startswith("/"):
        raise RegistryError(f"{entry_name}: {field} must be a non-empty repository-relative path")
    path = PurePosixPath(value)
    if ".." in path.parts or path.is_absolute():
        raise RegistryError(f"{entry_name}: {field} must stay inside its repository")
    return value


def _checkout_path(entry: dict[str, Any], registry_path: Path) -> Path:
    value = entry.get("local_checkout")
    if not isinstance(value, str) or not value:
        raise RegistryError(f"{entry['name']}: local_checkout is required")
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = registry_path.parent / path
    return path.resolve()


def _index_path(entry: dict[str, Any], registry_path: Path) -> tuple[Path, Path]:
    checkout = _checkout_path(entry, registry_path)
    relative = _relative_path(entry.get("index"), "index", entry["name"])
    return checkout, checkout / relative


def load_registry(path: Path | str = REPOSITORY_ROOT / DEFAULT_REGISTRY) -> dict[str, Any]:
    """Load and validate metadata without fetching or inventing repositories."""
    registry_path = Path(path).resolve()
    registry = load_json(registry_path)
    if registry.get("schema_version") != "1.0":
        raise RegistryError("registry schema_version must be '1.0'")
    repositories = registry.get("repositories")
    if not isinstance(repositories, list) or not repositories:
        raise RegistryError("registry.repositories must be a non-empty list")
    names: set[str] = set()
    urls: set[str] = set()
    for entry in repositories:
        if not isinstance(entry, dict):
            raise RegistryError("each registry repository must be an object")
        missing = [field for field in REQUIRED_FIELDS if field not in entry]
        if missing:
            raise RegistryError(f"registry entry is missing: {', '.join(missing)}")
        name = entry["name"]
        if not isinstance(name, str) or not name.strip():
            raise RegistryError("repository name must be non-empty")
        if name in names:
            raise RegistryError(f"duplicate repository name: {name}")
        names.add(name)
        url = entry["github_url"]
        if not isinstance(url, str) or not url.startswith("https://github.com/") or url.count("/") < 4:
            raise RegistryError(f"{name}: github_url must be a full GitHub repository URL")
        if url in urls:
            raise RegistryError(f"duplicate GitHub URL: {url}")
        urls.add(url)
        for field in ("agent_guide", "catalog", "index"):
            _relative_path(entry[field], field, name)
        sections = entry["sections"]
        if not isinstance(sections, list) or not sections:
            raise RegistryError(f"{name}: sections must be a non-empty list")
        for section in sections:
            if not isinstance(section, dict) or not all(key in section for key in ("path", "kind", "description")):
                raise RegistryError(f"{name}: each section needs path, kind, and description")
            _relative_path(section["path"].rstrip("/") or ".", "sections.path", name)
        _git_checkout(_checkout_path(entry, registry_path), name)
    return registry


def _git_checkout(path: Path, entry_name: str) -> None:
    if not path.is_dir():
        raise RegistryError(f"{entry_name}: local checkout does not exist: {path}")
    result = subprocess.run(
        ["git", "-C", str(path), "rev-parse", "--verify", "HEAD^{commit}"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode:
        raise RegistryError(f"{entry_name}: local checkout is not a Git repository: {path}")


def build_registry_indexes(
    registry_path: Path | str = REPOSITORY_ROOT / DEFAULT_REGISTRY,
    *,
    repository: str | None = None,
    ref: str | None = None,
    update_pointer: bool = True,
) -> list[dict[str, Any]]:
    """Build each selected repository's own index from its own Git commit.

    The registry pointer is updated after all selected indexes are written, so
    it always refers to the snapshot that was actually indexed.  Commit the
    registry and generated index files together; the snapshot deliberately
    describes the source commit before that metadata-only commit.
    """
    registry_path = Path(registry_path).resolve()
    registry = load_registry(registry_path)
    selected = [entry for entry in registry["repositories"] if repository is None or entry["name"] == repository]
    if repository is not None and not selected:
        raise RegistryError(f"unknown repository: {repository}")
    reports: list[dict[str, Any]] = []
    for entry in selected:
        checkout, destination = _index_path(entry, registry_path)
        _git_checkout(checkout, entry["name"])
        index, operation = build_index(checkout, ref or "HEAD")
        write_json_atomic(destination, index)
        if update_pointer:
            entry["latest_indexed_commit"] = index["snapshot"]["commit"]
        reports.append(
            {
                "repository": entry["name"],
                "checkout": str(checkout),
                "output": str(destination),
                "snapshot": index["snapshot"],
                "operation": operation,
            }
        )
    if update_pointer:
        write_json_atomic(registry_path, registry)
    return reports


def verify_registry_indexes(
    registry_path: Path | str = REPOSITORY_ROOT / DEFAULT_REGISTRY,
) -> list[dict[str, Any]]:
    """Verify every registered index against its own recorded Git snapshot."""
    registry_path = Path(registry_path).resolve()
    registry = load_registry(registry_path)
    results: list[dict[str, Any]] = []
    for entry in registry["repositories"]:
        checkout, destination = _index_path(entry, registry_path)
        _git_checkout(checkout, entry["name"])
        if not destination.is_file():
            raise RegistryError(f"{entry['name']}: index has not been generated: {destination}")
        saved = load_json(destination)
        commit = saved.get("snapshot", {}).get("commit")
        if not commit:
            raise RegistryError(f"{entry['name']}: index has no snapshot.commit")
        expected, _ = build_index(checkout, commit)
        for key in ("snapshot", "statistics", "records"):
            if saved.get(key) != expected.get(key):
                raise RegistryError(f"{entry['name']}: index mismatch in {key} at {commit}")
        pointer = entry.get("latest_indexed_commit")
        if pointer is not None and pointer != commit:
            raise RegistryError(
                f"{entry['name']}: latest_indexed_commit {pointer} does not match index snapshot {commit}"
            )
        results.append({"repository": entry["name"], "ok": True, "commit": commit, "index": str(destination)})
    return results


def query_registry(
    query: str,
    *,
    registry_path: Path | str = REPOSITORY_ROOT / DEFAULT_REGISTRY,
    repository: str | None = None,
    project: str | None = None,
    topic: str | None = None,
    limit: int = 20,
) -> list[dict[str, Any]]:
    """Search independent indexes and retain provenance on every result."""
    if limit < 1:
        raise ValueError("limit must be positive")
    registry_path = Path(registry_path).resolve()
    registry = load_registry(registry_path)
    wanted_repository = repository.casefold() if repository else None
    results: list[dict[str, Any]] = []
    for entry in registry["repositories"]:
        if wanted_repository and entry["name"].casefold() != wanted_repository:
            continue
        checkout, destination = _index_path(entry, registry_path)
        _git_checkout(checkout, entry["name"])
        if not destination.is_file():
            raise RegistryError(f"{entry['name']}: index has not been generated: {destination}")
        index = load_json(destination)
        # Fetch enough candidates from each index before applying the global
        # limit; otherwise a large repository could hide a strong match in another.
        candidates = search_index(
            index,
            query,
            project=project,
            topic=topic,
            limit=max(limit, len(index.get("records", []))),
        )
        for candidate in candidates:
            item = copy.deepcopy(candidate)
            item["repository"] = entry["name"]
            item["repository_url"] = entry["github_url"]
            item["registry_index"] = str(destination)
            item["source"] = {
                "repository": entry["name"],
                "path": item.get("path"),
                "blob_sha": item.get("blob_sha"),
                "github_url": item.get("github_url"),
            }
            results.append(item)
    if wanted_repository and not any(entry["name"].casefold() == wanted_repository for entry in registry["repositories"]):
        raise RegistryError(f"unknown repository: {repository}")
    results.sort(key=lambda item: (-item.get("score", 0), item["repository"].casefold(), item["path"]))
    return results[:limit]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", default=str(REPOSITORY_ROOT / DEFAULT_REGISTRY))
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate = subparsers.add_parser("validate")
    validate.add_argument("--check-indexes", action="store_true")

    build = subparsers.add_parser("build")
    build.add_argument("--repository")
    build.add_argument("--ref")
    build.add_argument("--no-update-pointer", action="store_true")

    query = subparsers.add_parser("query")
    query.add_argument("query")
    query.add_argument("--repository")
    query.add_argument("--project")
    query.add_argument("--topic")
    query.add_argument("--limit", type=int, default=20)
    query.add_argument("--format", choices=("json", "text"), default="text")

    args = parser.parse_args(argv)
    registry_path = Path(args.registry).resolve()
    try:
        if args.command == "validate":
            registry = load_registry(registry_path)
            result: Any = {"ok": True, "repositories": [entry["name"] for entry in registry["repositories"]]}
            if args.check_indexes:
                result["indexes"] = verify_registry_indexes(registry_path)
            print(json.dumps(result, ensure_ascii=False, sort_keys=True))
            return 0
        if args.command == "build":
            reports = build_registry_indexes(
                registry_path,
                repository=args.repository,
                ref=args.ref,
                update_pointer=not args.no_update_pointer,
            )
            print(json.dumps({"ok": True, "reports": reports}, ensure_ascii=False, sort_keys=True))
            return 0
        results = query_registry(
            args.query,
            registry_path=registry_path,
            repository=args.repository,
            project=args.project,
            topic=args.topic,
            limit=args.limit,
        )
        if args.format == "json":
            print(json.dumps(results, ensure_ascii=False, indent=2, sort_keys=True))
        else:
            for item in results:
                print(f"{item['repository']}\t{item['path']}\t{item.get('score', 0)}")
                if item.get("summary"):
                    print(f"  {item['summary']}")
                if item.get("source", {}).get("github_url"):
                    print(f"  {item['source']['github_url']}")
        return 0
    except (RegistryError, OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

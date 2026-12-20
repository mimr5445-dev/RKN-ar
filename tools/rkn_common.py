"""Shared, side-effect-free helpers for the RKN-ar maintenance commands.

The archive is deliberately treated as read-only.  These helpers inspect Git
objects and metadata; they never rewrite or move an archived file.
"""
from __future__ import annotations

import json
import os
import posixpath
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import quote


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]

# Generated files are metadata about the source tree.  Excluding them from the
# source catalog prevents a catalog from having to contain its own hash (and
# makes repeated generation deterministic).  They remain available to agents.
GENERATED_OUTPUTS = (
    "docs/repository-catalog.json",
    "docs/repository-catalog.md",
    "docs/knowledge-index.json",
    "docs/review-report.md",
)

TEXT_EXTENSIONS = {
    ".md",
    ".txt",
    ".json",
    ".prompt",
    ".py",
    ".java",
    ".patch",
    ".tsv",
    ".gltf",
}
DOCX_EXTENSIONS = {".docx"}
SDOCX_EXTENSIONS = {".sdocx"}


def git(repo: Path | str, *args: str, input_bytes: bytes | None = None) -> bytes:
    """Run Git in *repo* and return stdout, with a useful error on failure."""
    command = ["git", "-C", str(repo), *args]
    result = subprocess.run(
        command,
        input=input_bytes,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode:
        message = result.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"Command failed ({' '.join(command)}): {message}")
    return result.stdout


def git_text(repo: Path | str, *args: str) -> str:
    return git(repo, *args).decode("utf-8", errors="strict").strip()


def resolve_commit(repo: Path | str, ref: str = "HEAD") -> str:
    return git_text(repo, "rev-parse", "--verify", f"{ref}^{{commit}}")


def resolve_tree(repo: Path | str, ref: str = "HEAD") -> str:
    commit = resolve_commit(repo, ref)
    return git_text(repo, "rev-parse", "--verify", f"{commit}^{{tree}}")


def _decode_git_path(value: bytes) -> str:
    # -z makes Git emit raw path bytes rather than quoted path names.  Git
    # paths in this repository are UTF-8; surrogateescape keeps unusual names
    # inspectable instead of making the whole catalog fail.
    return value.decode("utf-8", errors="surrogateescape")


def tree_entries(repo: Path | str, ref: str = "HEAD") -> list[dict[str, Any]]:
    """Return blob and tree records from a Git tree, including blob sizes.

    The output is based only on Git metadata.  In particular, no archived file
    is opened to build the structural catalog.
    """
    commit = resolve_commit(repo, ref)
    raw = git(repo, "ls-tree", "-r", "-t", "-l", "-z", "--full-tree", commit)
    entries: list[dict[str, Any]] = []
    for record in raw.split(b"\0"):
        if not record:
            continue
        metadata, raw_path = record.split(b"\t", 1)
        fields = metadata.decode("ascii").split()
        if len(fields) < 4:
            raise ValueError(f"Unexpected git ls-tree record: {record!r}")
        mode, object_type, oid, size_text = fields[:4]
        path = _decode_git_path(raw_path)
        is_blob = object_type == "blob"
        entries.append(
            {
                "path": path,
                "object_type": object_type,
                "mode": mode,
                "git_sha": oid,
                "blob_sha": oid if is_blob else None,
                "tree_sha": None if is_blob else oid,
                "size_bytes": int(size_text) if is_blob else None,
            }
        )
    entries.sort(key=lambda item: (item["path"], item["object_type"]))
    return entries


def source_tree_entries(
    repo: Path | str, ref: str = "HEAD", *, include_generated: bool = False
) -> list[dict[str, Any]]:
    """Return tree entries in the catalog's source scope.

    Generated indexes are excluded by default to avoid recursive hashes.  The
    exclusion is recorded in each generated document, not hidden.
    """
    entries = tree_entries(repo, ref)
    if include_generated:
        return entries
    return [
        entry
        for entry in entries
        if not (entry["object_type"] == "blob" and entry["path"] in GENERATED_OUTPUTS)
    ]


def blob_paths(entries: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    return [entry for entry in entries if entry["object_type"] == "blob"]


def extension_for(path: str) -> str:
    name = posixpath.basename(path)
    if name == ".gitkeep":
        return ".gitkeep"
    return posixpath.splitext(name)[1].lower()


def is_gitkeep(path: str) -> bool:
    return posixpath.basename(path) == ".gitkeep"


def section_for_path(path: str) -> str:
    """Infer a stable section without reading the file's contents."""
    parts = path.split("/")
    if len(parts) >= 2 and parts[0] == "archive":
        if len(parts) >= 3 and parts[1] == "أرشيف-راكان" and parts[2] == "الوارد":
            if len(parts) == 3:
                return "الوارد"
            if len(parts) == 4:
                return "الوارد/جذر"
            return parts[3]
        if len(parts) >= 2 and parts[1] == "أرشيف_راكان_المعرفي":
            if len(parts) <= 3:
                return "المعرفي/جذر"
            return "المعرفي/" + parts[2]
        return "أرشيف"
    if parts[0] in {"docs", "tools", "tests"}:
        return parts[0]
    return "جذر المستودع"


def category_for_path(path: str, object_type: str = "blob") -> str:
    if object_type == "tree":
        return "directory"
    if is_gitkeep(path):
        return "infrastructure"
    if path.startswith("tools/") or path.startswith("tests/"):
        return "tooling"
    if path.startswith("docs/") or path == "README.md" or path == "AGENTS.md":
        return "documentation"
    return "content"


def content_markers(path: str) -> dict[str, bool]:
    extension = extension_for(path)
    text_extractable = extension in TEXT_EXTENSIONS or extension in DOCX_EXTENSIONS or extension in SDOCX_EXTENSIONS
    return {
        "gitkeep": is_gitkeep(path),
        "text_extractable": text_extractable,
        "zip_container": extension == ".zip",
        "binary_or_unsupported": not text_extractable and extension != ".zip" and not is_gitkeep(path),
    }


def size_band(size: int) -> str:
    if size == 0:
        return "0"
    if size < 1024:
        return "1B-1KiB"
    if size < 1024 * 1024:
        return "1KiB-1MiB"
    if size < 10 * 1024 * 1024:
        return "1MiB-10MiB"
    if size < 100 * 1024 * 1024:
        return "10MiB-100MiB"
    return "100MiB+"


def infer_project(path: str) -> str:
    """Return a conservative project label based on the path only."""
    lowered = path.casefold()
    if "skill-architect" in lowered:
        return "skill-architect"
    if "prisma3d" in lowered:
        return "Prisma3D"
    if any(token in lowered for token in ("rakan", "rok-main", "rakanws")):
        return "Rakan"
    return "general"


def remote_github_url(repo: Path | str) -> str | None:
    result = subprocess.run(
        ["git", "-C", str(repo), "config", "--get", "remote.origin.url"],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    if result.returncode:
        return None
    value = result.stdout.decode("utf-8", errors="replace").strip()
    if value.startswith("git@github.com:"):
        value = "https://github.com/" + value[len("git@github.com:") :]
    elif value.startswith("ssh://git@github.com/"):
        value = "https://github.com/" + value[len("ssh://git@github.com/") :]
    if "github.com/" not in value:
        return None
    value = value.split("github.com/", 1)[1]
    value = value.removesuffix(".git").strip("/")
    if "/" not in value:
        return None
    return "https://github.com/" + value


def default_branch(repo: Path | str) -> str | None:
    result = subprocess.run(
        ["git", "-C", str(repo), "symbolic-ref", "--quiet", "--short", "refs/remotes/origin/HEAD"],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    if result.returncode == 0:
        value = result.stdout.decode("utf-8", errors="replace").strip()
        return value.removeprefix("origin/") or None
    return None


def repository_identity(repo: Path | str) -> dict[str, Any]:
    github_url = remote_github_url(repo)
    name = repo.name if isinstance(repo, Path) else Path(repo).name
    if github_url:
        name = github_url.rstrip("/").split("/")[-1]
    return {
        "name": name,
        "github_url": github_url,
        "default_branch": default_branch(repo),
    }


def github_url(repo: Path | str, ref: str, path: str, object_type: str = "blob") -> str | None:
    base = remote_github_url(repo)
    if not base:
        return None
    kind = "blob" if object_type == "blob" else "tree"
    return f"{base}/{kind}/{quote(ref, safe='')}/{quote(path, safe='/')}"


def load_json(path: Path | str) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return value


def write_json_atomic(path: Path | str, value: dict[str, Any]) -> None:
    """Write stable UTF-8 JSON without timestamps or platform-specific data."""
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    temporary_name: str | None = None
    try:
        with tempfile.NamedTemporaryFile(dir=destination.parent, prefix=destination.name + ".", delete=False) as handle:
            temporary_name = handle.name
            handle.write(payload)
        os.replace(temporary_name, destination)
    finally:
        if temporary_name and os.path.exists(temporary_name):
            os.unlink(temporary_name)


def write_text_atomic(path: Path | str, text: str) -> None:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary_name: str | None = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=destination.parent,
            prefix=destination.name + ".",
            mode="w",
            encoding="utf-8",
            newline="\n",
            delete=False,
        ) as handle:
            temporary_name = handle.name
            handle.write(text)
        os.replace(temporary_name, destination)
    finally:
        if temporary_name and os.path.exists(temporary_name):
            os.unlink(temporary_name)

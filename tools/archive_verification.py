"""Reproducible, read-only verification of the archive manifest and ZIP CRC.

Example:
    python3 -m tools.archive_verification --output /tmp/rkn-archive-verification.json

The manifest is compared with Git blobs at the recorded HEAD, not with a
hand-maintained count.  ZIP inspection is bounded and never writes to archive/.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from .knowledge_index import inspect_zip
from .rkn_common import (
    REPOSITORY_ROOT,
    blob_paths,
    extension_for,
    git,
    is_gitkeep,
    resolve_commit,
    resolve_tree,
    source_tree_entries,
    write_json_atomic,
)


ARCHIVE_ROOTS = (
    "archive/أرشيف-راكان/الوارد/",
    "archive/أرشيف_راكان_المعرفي/",
)


def _manifest_rows(path: Path) -> list[tuple[str, int, str]]:
    rows: list[tuple[str, int, str]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line:
            continue
        fields = line.split("\t")
        if fields[0] == "path" and line_number == 1:
            continue
        if len(fields) != 3:
            raise ValueError(f"Invalid manifest row {line_number}: expected 3 tab-separated fields")
        relative, size_text, sha256 = fields
        size = int(size_text)
        if size < 0 or len(sha256) != 64 or any(char not in "0123456789abcdefABCDEF" for char in sha256):
            raise ValueError(f"Invalid manifest size or SHA-256 at row {line_number}")
        rows.append((relative, size, sha256.lower()))
    return rows


def verify_archive(
    repo: Path | str = REPOSITORY_ROOT,
    manifest_path: Path | str = REPOSITORY_ROOT / "docs/archive-manifest.tsv",
    *,
    ref: str = "HEAD",
    skip_zip: bool = False,
) -> dict[str, Any]:
    """Return a deterministic verification report; never modify source files."""
    repo = Path(repo).resolve()
    manifest_path = Path(manifest_path).resolve()
    commit = resolve_commit(repo, ref)
    tree = resolve_tree(repo, commit)
    entries = blob_paths(source_tree_entries(repo, commit, include_generated=True))
    by_path = {entry["path"]: entry for entry in entries}
    rows = _manifest_rows(manifest_path)
    manifest_paths = [path for path, _, _ in rows]
    if len(set(manifest_paths)) != len(manifest_paths):
        raise ValueError("Manifest contains duplicate paths")

    failures: list[dict[str, Any]] = []
    for relative, expected_size, expected_sha in rows:
        entry = by_path.get(relative)
        if entry is None:
            failures.append({"path": relative, "reason": "missing_from_git"})
            continue
        data = git(repo, "cat-file", "blob", entry["blob_sha"])
        actual_sha = hashlib.sha256(data).hexdigest()
        if len(data) != expected_size or entry["size_bytes"] != expected_size:
            failures.append(
                {
                    "path": relative,
                    "reason": "size_mismatch",
                    "manifest_size": expected_size,
                    "git_size": entry["size_bytes"],
                }
            )
        if actual_sha != expected_sha:
            failures.append(
                {
                    "path": relative,
                    "reason": "sha256_mismatch",
                    "manifest_sha256": expected_sha,
                    "git_sha256": actual_sha,
                }
            )

    actual_paths = {
        entry["path"]
        for entry in entries
        if any(entry["path"].startswith(root) for root in ARCHIVE_ROOTS) and not is_gitkeep(entry["path"])
    }
    path_failures: list[dict[str, str]] = []
    for path in sorted(set(manifest_paths) - actual_paths):
        path_failures.append({"path": path, "reason": "manifest_not_in_archive_roots"})
    for path in sorted(actual_paths - set(manifest_paths)):
        path_failures.append({"path": path, "reason": "archive_file_missing_from_manifest"})

    zip_results: list[dict[str, Any]] = []
    if not skip_zip:
        for entry in entries:
            if extension_for(entry["path"]) != ".zip":
                continue
            result = inspect_zip(repo, entry["path"], commit)
            zip_results.append(
                {
                    "path": entry["path"],
                    "status": result["status"],
                    "crc_ok": result.get("crc_ok"),
                    "bad_entry": result.get("bad_entry"),
                    "reason": result.get("reason"),
                }
            )
    zip_failures = [result for result in zip_results if result["status"] != "ok"]
    status_counts = Counter(result["status"] for result in zip_results)
    report = {
        "schema_version": "1.0",
        "snapshot": {"commit": commit, "tree": tree},
        "manifest": {
            "path": str(manifest_path),
            "records": len(rows),
            "bytes": sum(size for _, size, _ in rows),
            "ok": not failures,
            "failures": failures,
        },
        "archive_content": {
            "files": len(actual_paths),
            "manifest_paths_match": not path_failures,
            "failures": path_failures,
        },
        "zip": {
            "count": len(zip_results),
            "skipped": skip_zip,
            "status_counts": dict(sorted(status_counts.items())),
            "ok": not zip_failures,
            "failures": zip_failures,
            "limits": {
                "file_bytes": 100 * 1024 * 1024,
                "entries": 2000,
                "uncompressed_bytes": 200 * 1024 * 1024,
            },
        },
    }
    report["ok"] = (
        report["manifest"]["ok"]
        and report["archive_content"]["manifest_paths_match"]
        and (skip_zip or report["zip"]["ok"])
    )
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=str(REPOSITORY_ROOT))
    parser.add_argument("--manifest", default=str(REPOSITORY_ROOT / "docs/archive-manifest.tsv"))
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--output", default=None, help="Optional JSON report path")
    parser.add_argument("--skip-zip", action="store_true", help="Check manifest only")
    args = parser.parse_args(argv)
    try:
        report = verify_archive(args.repo, args.manifest, ref=args.ref, skip_zip=args.skip_zip)
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.output:
        write_json_atomic(args.output, report)
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())

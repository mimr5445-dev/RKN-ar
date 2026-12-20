"""Build and verify a deterministic, Git-backed repository catalog.

Usage:
    python3 -m tools.repository_catalog build
    python3 -m tools.repository_catalog verify

Only Git tree metadata is read.  File contents are not opened for this catalog.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from .rkn_common import (
    GENERATED_OUTPUTS,
    REPOSITORY_ROOT,
    blob_paths,
    category_for_path,
    content_markers,
    extension_for,
    github_url,
    is_gitkeep,
    load_json,
    repository_identity,
    resolve_commit,
    resolve_tree,
    section_for_path,
    size_band,
    source_tree_entries,
    write_json_atomic,
    write_text_atomic,
)


CATALOG_SCHEMA_VERSION = "1.0"
DEFAULT_CATALOG = "docs/repository-catalog.json"
DEFAULT_MARKDOWN = "docs/repository-catalog.md"


def _entry_record(repo: Path, entry: dict[str, Any], commit: str) -> dict[str, Any]:
    path = entry["path"]
    object_type = entry["object_type"]
    is_file = object_type == "blob"
    record: dict[str, Any] = {
        "path": path,
        "type": "file" if is_file else "directory",
        "name": path.rsplit("/", 1)[-1],
        "parent": path.rsplit("/", 1)[0] if "/" in path else "",
        "extension": extension_for(path) if is_file else None,
        "size_bytes": entry["size_bytes"] if is_file else None,
        "size_band": size_band(entry["size_bytes"]) if is_file else None,
        "object_type": object_type,
        "git_sha": entry["git_sha"],
        "blob_sha": entry["blob_sha"],
        "tree_sha": entry["tree_sha"],
        "section": section_for_path(path),
        "category": category_for_path(path, object_type),
        "is_gitkeep": is_gitkeep(path) if is_file else False,
        "github_url": github_url(repo, commit, path, object_type),
        "content_markers": content_markers(path) if is_file else None,
    }
    return record


def _statistics(records: list[dict[str, Any]]) -> dict[str, Any]:
    files = [record for record in records if record["type"] == "file"]
    directories = [record for record in records if record["type"] == "directory"]
    content = [record for record in files if not record["is_gitkeep"]]
    gitkeep = [record for record in files if record["is_gitkeep"]]
    by_section: dict[str, dict[str, int]] = defaultdict(lambda: {"files": 0, "content_files": 0, "gitkeep_files": 0, "bytes": 0})
    for record in files:
        section = by_section[record["section"]]
        section["files"] += 1
        section["bytes"] += record["size_bytes"] or 0
        if record["is_gitkeep"]:
            section["gitkeep_files"] += 1
        else:
            section["content_files"] += 1
    extensions = Counter(record["extension"] or "<none>" for record in files)
    bands = Counter(record["size_band"] or "<none>" for record in files)
    return {
        "entries": len(records),
        "files": len(files),
        "directories": len(directories),
        "content_files": len(content),
        "gitkeep_files": len(gitkeep),
        "non_gitkeep_files": len(content),
        "total_bytes": sum(record["size_bytes"] or 0 for record in files),
        "by_section": dict(sorted(by_section.items())),
        "by_extension": dict(sorted(extensions.items())),
        "by_size_band": dict(sorted(bands.items())),
    }


def _duplicates(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        # Empty .gitkeep files are infrastructure, not meaningful content
        # duplicates.  Other identical blobs are useful signals.
        if record["type"] == "file" and not record["is_gitkeep"]:
            groups[record["blob_sha"]].append(record)
    duplicates = []
    for blob_sha, group in groups.items():
        if len(group) < 2:
            continue
        paths = sorted(item["path"] for item in group)
        duplicates.append(
            {
                "blob_sha": blob_sha,
                "size_bytes": group[0]["size_bytes"],
                "paths": paths,
                "count": len(paths),
            }
        )
    duplicates.sort(key=lambda item: (-item["count"], item["blob_sha"]))
    return duplicates


def build_catalog(repo: Path | str = REPOSITORY_ROOT, ref: str = "HEAD", *, include_generated: bool = False) -> dict[str, Any]:
    repo = Path(repo).resolve()
    commit = resolve_commit(repo, ref)
    tree = resolve_tree(repo, commit)
    entries = source_tree_entries(repo, commit, include_generated=include_generated)
    records = [_entry_record(repo, entry, commit) for entry in entries]
    identity = repository_identity(repo)
    return {
        "schema_version": CATALOG_SCHEMA_VERSION,
        "repository": identity,
        "snapshot": {
            "commit": commit,
            "tree": tree,
            "source": "git ls-tree -r -t -l -z",
        },
        "scope": {
            "generated_outputs_excluded": list(GENERATED_OUTPUTS) if not include_generated else [],
            "note": "Generated indexes are metadata and are excluded to avoid recursive hashes; all other Git blobs and trees are listed.",
        },
        "statistics": _statistics(records),
        "duplicates": _duplicates(records),
        "entries": records,
    }


def _markdown(catalog: dict[str, Any]) -> str:
    stats = catalog["statistics"]
    snapshot = catalog["snapshot"]
    repository = catalog["repository"]
    lines = [
        "# فهرس المستودع القياسي",
        "",
        "هذا الملف ملخص إنساني؛ القائمة الكاملة والبيانات الثابتة في [`repository-catalog.json`](repository-catalog.json).",
        "الفهرس مبني من بيانات Git فقط، ولا يفتح ملفات الأرشيف لإنشاء البنية.",
        "",
        "## لقطة المصدر",
        "",
        f"- المستودع: `{repository['name']}`",
        f"- commit: `{snapshot['commit']}`",
        f"- tree: `{snapshot['tree']}`",
        f"- الملفات: **{stats['files']}**؛ المجلدات: **{stats['directories']}**؛ إجمالي الإدخالات: **{stats['entries']}**.",
        f"- ملفات المحتوى غير `.gitkeep`: **{stats['content_files']}**؛ علامات `.gitkeep`: **{stats['gitkeep_files']}**.",
        f"- إجمالي أحجام الكائنات (Git blobs): **{stats['total_bytes']} بايت**.",
        "",
        "> النطاق يستثني الملفات المولدة نفسها (`repository-catalog.*` و`knowledge-index.json` و`review-report.md`) لتجنب التبعية الدائرية.",
        "> الأرقام أعلاه تصف لقطة Git المذكورة، وليست عدّادًا يدويًا يتقادم.",
        "",
        "## الأقسام",
        "",
        "| القسم | ملفات | محتوى | .gitkeep | بايت |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for section, values in stats["by_section"].items():
        lines.append(f"| `{section}` | {values['files']} | {values['content_files']} | {values['gitkeep_files']} | {values['bytes']} |")
    lines.extend([
        "",
        "## الأنواع والأحجام",
        "",
        "| الامتداد | عدد الملفات |",
        "| --- | ---: |",
    ])
    for extension, count in stats["by_extension"].items():
        lines.append(f"| `{extension}` | {count} |")
    lines.extend([
        "",
        "| نطاق الحجم | عدد الملفات |",
        "| --- | ---: |",
    ])
    for band, count in stats["by_size_band"].items():
        lines.append(f"| `{band}` | {count} |")
    lines.extend([
        "",
        "## تكرارات البصمة",
        "",
        "التكرار هنا مبني على Git blob SHA، وليس على تشابه الاسم. علامات `.gitkeep` مستبعدة من هذه القائمة.",
        "",
    ])
    if not catalog["duplicates"]:
        lines.append("لا توجد مجموعات تكرار بين ملفات المحتوى في هذه اللقطة.")
    else:
        for group in catalog["duplicates"]:
            lines.append(f"- `{group['blob_sha']}` — {group['count']} ملفات، {group['size_bytes']} بايت:")
            for path in group["paths"]:
                lines.append(f"  - `{path}`")
    lines.extend([
        "",
        "## استخدام الوكيل",
        "",
        "ابدأ من هذا الفهرس أو من `docs/knowledge-index.json` للبحث النصي، ثم افتح المسار الأصلي عند الحاجة فقط.",
        "كل سجل ملف يحتوي `path` و`blob_sha` و`github_url`؛ كل سجل مجلد يحتوي `tree_sha` ورابط GitHub.",
        "",
        "إعادة التوليد والتحقق:",
        "",
        "```bash",
        "python3 -m tools.repository_catalog build",
        "python3 -m tools.repository_catalog verify",
        "```",
        "",
    ])
    return "\n".join(lines)


def verify_catalog(repo: Path | str, catalog_path: Path | str) -> dict[str, Any]:
    repo = Path(repo).resolve()
    saved = load_json(catalog_path)
    commit = saved.get("snapshot", {}).get("commit")
    if not commit:
        raise ValueError("Catalog has no snapshot.commit; cannot verify it")
    include_generated = not bool(saved.get("scope", {}).get("generated_outputs_excluded"))
    expected = build_catalog(repo, commit, include_generated=include_generated)
    # Repository identity/default branch can change independently of the tree;
    # compare the source snapshot and all derived records/statistics instead.
    for key in ("snapshot", "scope", "statistics", "duplicates", "entries"):
        if saved.get(key) != expected.get(key):
            return {"ok": False, "catalog": str(catalog_path), "commit": commit, "mismatch": key}
    return {"ok": True, "catalog": str(catalog_path), "commit": commit, "tree": expected["snapshot"]["tree"]}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=str(REPOSITORY_ROOT), help="Git repository path")
    subparsers = parser.add_subparsers(dest="command", required=True)
    build_parser = subparsers.add_parser("build", help="Generate catalog JSON and Markdown")
    build_parser.add_argument("--ref", default="HEAD")
    build_parser.add_argument("--output", default=DEFAULT_CATALOG)
    build_parser.add_argument("--markdown", default=DEFAULT_MARKDOWN)
    build_parser.add_argument("--include-generated", action="store_true")
    verify_parser = subparsers.add_parser("verify", help="Verify a saved catalog against its snapshot commit")
    verify_parser.add_argument("--catalog", default=DEFAULT_CATALOG)
    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve()
    if args.command == "build":
        catalog = build_catalog(repo, args.ref, include_generated=args.include_generated)
        write_json_atomic(args.output, catalog)
        write_text_atomic(args.markdown, _markdown(catalog))
        print(json.dumps({"ok": True, "output": args.output, "markdown": args.markdown, "snapshot": catalog["snapshot"], "statistics": catalog["statistics"]}, ensure_ascii=False))
        return 0
    result = verify_catalog(repo, args.catalog)
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())

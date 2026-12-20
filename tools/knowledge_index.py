"""Incremental, searchable knowledge index for the RKN-ar archive.

The index stores metadata and short excerpts, never a replacement for the
original files.  ZIP containers are deferred during normal indexing.  DOCX and
SDOCX have bounded, best-effort text extractors; unsupported formats are
explicit rather than silently omitted.

Commands:
    python3 -m tools.knowledge_index build
    python3 -m tools.knowledge_index update
    python3 -m tools.knowledge_index rebuild
    python3 -m tools.knowledge_index inspect "archive/path/file.zip"
    python3 -m tools.knowledge_index search "الموضوع" --project Rakan
"""
from __future__ import annotations

import argparse
import copy
import io
import json
import re
import subprocess
import sys
import unicodedata
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any, Iterable

from .rkn_common import (
    GENERATED_OUTPUTS,
    REPOSITORY_ROOT,
    blob_paths,
    content_markers,
    extension_for,
    github_url,
    infer_project,
    is_gitkeep,
    load_json,
    repository_identity,
    resolve_commit,
    resolve_tree,
    section_for_path,
    source_tree_entries,
    write_json_atomic,
)


INDEX_SCHEMA_VERSION = "1.0"
DEFAULT_INDEX = "docs/knowledge-index.json"
MAX_TEXT_BYTES = 2 * 1024 * 1024
MAX_DOCX_BYTES = 25 * 1024 * 1024
MAX_SDOCX_BYTES = 20 * 1024 * 1024
MAX_DOCX_XML_BYTES = 20 * 1024 * 1024
MAX_SDOCX_PAGES = 80
MAX_SDOCX_PAGE_BYTES = 1024 * 1024
MAX_EXTRACTED_CHARACTERS = 30_000
MAX_ZIP_BYTES = 100 * 1024 * 1024
MAX_ZIP_ENTRIES = 2000
MAX_ZIP_UNCOMPRESSED_BYTES = 200 * 1024 * 1024
MAX_ZIP_ENTRY_LIST = 100
SUMMARY_CHARACTERS = 500

# These are intentionally conservative stop words.  Path terms are added as
# well, so a file remains discoverable even when its body is unsupported.
STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "in", "is", "it",
    "of", "on", "or", "that", "this", "to", "with", "the", "من", "في", "على", "إلى",
    "عن", "الذي", "التي", "التي", "و", "أو", "لم", "ليس", "كان", "كانت", "هذا", "هذه",
    "ذلك", "تلك", "له", "لها", "لهم", "نه", "اله", "بال", "كال", "فال", "وال", "لل",
}
WORD_RE = re.compile(r"[^\W_]+(?:[-'][^\W_]+)*", re.UNICODE)
UUID_RE = re.compile(r"^[0-9a-fA-F]{8}-[0-9a-fA-F-]{27,}$")


def _useful_word(word: str) -> bool:
    if len(word) <= 1 or word in STOP_WORDS or UUID_RE.fullmatch(word):
        return False
    if re.search(r"[0-9a-fA-F]{8}-", word) or re.fullmatch(r"[0-9a-fA-F]{32,}", word):
        return False
    return True


def normalize_for_search(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).casefold()
    return "".join(char for char in value if unicodedata.category(char) != "Mn")


def clean_text(value: str) -> str:
    value = value.replace("\x00", " ")
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    return re.sub(r"[ \t\f\v]+", " ", value)


def _path_keywords(path: str) -> list[str]:
    stem = Path(path).stem
    words = WORD_RE.findall(normalize_for_search(stem))
    return sorted({word for word in words if _useful_word(word)})[:12]


def _keywords(text: str, path: str, limit: int = 12) -> list[str]:
    normalized = normalize_for_search(text)
    words = [word for word in WORD_RE.findall(normalized) if _useful_word(word)]
    counts = Counter(words)
    counts.update(_path_keywords(path))
    # Frequency first, then lexical order makes output independent of hash
    # randomization and of filesystem traversal order.
    return [word for word, _ in sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:limit]]


def _topics(text: str, path: str, section: str, keywords: list[str]) -> list[str]:
    haystack = normalize_for_search(path + "\n" + text)
    token_set = set(keywords)
    rules = [
        (("الذكاء الاصطناعي", "ذكاء اصطناعي", "agent", "agents", "وكلاء"), "الذكاء الاصطناعي والوكلاء"),
        (("برمجة", "برنامج", "تطبيق", "تطبيقات", "python", "javascript", "android"), "البرمجة والتطبيقات"),
        (("تصميم", "واجهات", "أنيميشن", "animation", "design"), "التصميم والأنيميشن"),
        (("مشروع", "مشاريع", "project", "projects"), "المشاريع والأعمال"),
        (("بحث", "دراسة", "research", "reference"), "البحث والمراجع"),
        (("فيديو", "صوت", "video", "audio"), "صناعة المحتوى"),
        (("ملاحظات", "notes", "مذكرات"), "الملاحظات"),
    ]
    topics = {section}
    for needles, topic in rules:
        if any(needle in haystack or needle in token_set for needle in needles):
            topics.add(topic)
    return sorted(topics)


def _title_and_summary(text: str, path: str) -> tuple[str, str]:
    cleaned = clean_text(text).strip()
    if not cleaned:
        return Path(path).name, ""
    first_line = cleaned.splitlines()[0].strip() if cleaned.splitlines() else cleaned
    first_line = first_line.lstrip("#").strip()
    title = first_line[:160] if first_line else Path(path).name
    # A short excerpt is useful for search results, while the original remains
    # the source of truth.  Do not store the whole document in the index.
    summary = cleaned[:SUMMARY_CHARACTERS]
    return title, summary


def _read_blob(repo: Path, oid: str, size: int, limit: int) -> bytes | None:
    if size > limit:
        return None
    return subprocess.run(
        ["git", "-C", str(repo), "cat-file", "blob", oid],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    ).stdout


def _docx_text(data: bytes) -> tuple[str, dict[str, Any]]:
    metadata: dict[str, Any] = {"format": "docx"}
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        try:
            info = archive.getinfo("word/document.xml")
        except KeyError as exc:
            raise ValueError("DOCX has no word/document.xml") from exc
        if info.file_size > MAX_DOCX_XML_BYTES:
            metadata["truncated"] = True
            return "", metadata
        xml = archive.read(info)
    root = ET.fromstring(xml)
    # The namespace is the standard WordprocessingML namespace.
    namespace = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    paragraphs: list[str] = []
    for paragraph in root.iter(namespace + "p"):
        pieces: list[str] = []
        for node in paragraph.iter():
            if node.tag == namespace + "t" and node.text:
                pieces.append(node.text)
            elif node.tag == namespace + "tab":
                pieces.append("\t")
            elif node.tag == namespace + "br":
                pieces.append("\n")
        if pieces:
            paragraphs.append("".join(pieces))
    text = "\n".join(paragraphs)
    if len(text) > MAX_EXTRACTED_CHARACTERS:
        text = text[:MAX_EXTRACTED_CHARACTERS]
        metadata["truncated"] = True
    metadata["characters"] = len(text)
    return text, metadata


def _printable_runs(decoded: str) -> list[str]:
    """Extract conservative text runs from SDocx UTF-16LE page streams.

    SDocx pages contain binary fields as well as text.  Only ASCII and known
    Arabic Unicode blocks are accepted; other scripts and binary noise break a
    run.  This is intentionally best-effort and is labeled partial.
    """
    runs: list[str] = []
    current: list[str] = []

    def allowed(char: str) -> bool:
        code = ord(char)
        if char.isascii():
            return char.isprintable() or char in "\n\t"
        return (
            0x0600 <= code <= 0x06FF
            or 0x0750 <= code <= 0x077F
            or 0x08A0 <= code <= 0x08FF
            or 0xFB50 <= code <= 0xFDFF
            or 0xFE70 <= code <= 0xFEFF
        )

    def flush() -> None:
        nonlocal current
        if current:
            candidate = " ".join("".join(current).split())
            letters = sum(char.isalpha() for char in candidate)
            has_arabic = any(0x0600 <= ord(char) <= 0x06FF or 0xFB50 <= ord(char) <= 0xFDFF for char in candidate)
            # UUIDs, hex identifiers, and single binary tokens are not useful
            # summaries.  Require prose-like word boundaries or a wholly
            # Arabic run; otherwise leave the SDocx record explicitly partial.
            has_identifier = bool(re.search(r"[0-9a-fA-F]{8}-", candidate) or re.search(r"[0-9a-fA-F]{32,}", candidate))
            word_count = sum(any(char.isalpha() for char in word) for word in candidate.split())
            wholly_arabic = has_arabic and not any(char.isascii() for char in candidate)
            if (
                not has_identifier
                and not any(char in candidate for char in "$_{}\\[\\]")
                and letters >= 4
                and (word_count >= 2 or (wholly_arabic and len(candidate) >= 8))
            ):
                runs.append(candidate[:500])
            current = []

    for char in decoded:
        if allowed(char):
            current.append(char)
        else:
            flush()
    flush()
    return runs


def _sdocx_text(data: bytes) -> tuple[str, dict[str, Any]]:
    metadata: dict[str, Any] = {"format": "sdocx", "partial": True}
    pages: list[str] = []
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        names = sorted(name for name in archive.namelist() if name.endswith(".page"))
        metadata["pages_found"] = len(names)
        truncated = False
        for name in names[:MAX_SDOCX_PAGES]:
            info = archive.getinfo(name)
            if info.file_size > MAX_SDOCX_PAGE_BYTES:
                truncated = True
                continue
            raw = archive.read(info)
            # SDocx page streams contain UTF-16LE strings among binary fields.
            decoded = raw.decode("utf-16le", errors="ignore")
            pages.extend(_printable_runs(decoded))
            if sum(len(page) for page in pages) >= MAX_EXTRACTED_CHARACTERS:
                truncated = True
                break
        if len(names) > MAX_SDOCX_PAGES:
            truncated = True
    text = "\n".join(pages)[:MAX_EXTRACTED_CHARACTERS]
    metadata["truncated"] = truncated or len(text) >= MAX_EXTRACTED_CHARACTERS
    metadata["characters"] = len(text)
    return text, metadata


def _base_record(repo: Path, entry: dict[str, Any], commit: str) -> dict[str, Any]:
    path = entry["path"]
    extension = extension_for(path)
    section = section_for_path(path)
    return {
        "path": path,
        "type": "file",
        "name": path.rsplit("/", 1)[-1],
        "extension": extension,
        "section": section,
        "project": infer_project(path),
        "size_bytes": entry["size_bytes"],
        "blob_sha": entry["blob_sha"],
        "github_url": github_url(repo, commit, path, "blob"),
        "last_indexed_commit": commit,
        "title": path.rsplit("/", 1)[-1],
        "summary": "",
        "keywords": _path_keywords(path),
        "topics": [section],
        "confidence": 0.0,
        "extraction": {"status": "unsupported", "characters": 0},
        "content_markers": content_markers(path),
    }


def _finish_record(record: dict[str, Any], text: str, status: str, metadata: dict[str, Any] | None = None) -> dict[str, Any]:
    text = clean_text(text)
    title, summary = _title_and_summary(text, record["path"])
    keywords = _keywords(text, record["path"])
    extraction = {"status": status, "characters": len(text)}
    if metadata:
        extraction.update(metadata)
        extraction.pop("format", None)
        extraction.pop("characters", None)
    if not summary:
        extraction["reason"] = extraction.get("reason", "No text was extracted")
    base_confidence = {"text": 0.95, "docx": 0.85, "sdocx_partial": 0.45}.get(status, 0.1)
    record.update(
        {
            "title": title,
            "summary": summary,
            "keywords": keywords,
            "topics": _topics(text, record["path"], record["section"], keywords),
            "confidence": round(base_confidence if summary else min(base_confidence, 0.2), 2),
            "extraction": extraction,
        }
    )
    return record


def make_record(repo: Path, entry: dict[str, Any], commit: str, previous: dict[str, Any] | None = None) -> dict[str, Any]:
    """Create one record, reusing extraction only when the blob is identical."""
    record = _base_record(repo, entry, commit)
    path = entry["path"]
    extension = entry["extension"] if "extension" in entry else extension_for(path)
    if is_gitkeep(path):
        record["extraction"] = {"status": "infrastructure", "characters": 0, "reason": "Git structure marker"}
        record["confidence"] = 0.0
        return record
    if previous and previous.get("blob_sha") == entry["blob_sha"]:
        # A rename or a metadata-only commit must not re-read the content.
        reusable = previous.get("extraction", {}).get("status") not in {"error", "too_large"}
        if reusable:
            old_keywords = previous.get("keywords", [])
            for key in ("title", "summary", "extraction", "confidence"):
                if key in previous:
                    record[key] = copy.deepcopy(previous[key])
            record["keywords"] = sorted(set(old_keywords + _path_keywords(path)))
            record["topics"] = sorted(set(previous.get("topics", []) + [record["section"]]))
            record["extraction"]["content_reused"] = True
            return record
    if extension == ".zip":
        record["extraction"] = {
            "status": "deferred",
            "characters": 0,
            "reason": "ZIP container is not opened during routine indexing; use the inspect command on demand",
        }
        record["confidence"] = 0.1
        return record
    if extension in {".md", ".txt", ".json", ".prompt", ".py", ".java", ".patch", ".tsv", ".gltf"}:
        limit = MAX_TEXT_BYTES
    elif extension == ".docx":
        limit = MAX_DOCX_BYTES
    elif extension == ".sdocx":
        limit = MAX_SDOCX_BYTES
    else:
        record["extraction"] = {
            "status": "unsupported",
            "characters": 0,
            "reason": f"No selective text extractor for {extension or 'this extension'}",
        }
        record["confidence"] = 0.1
        return record
    try:
        data = _read_blob(repo, entry["blob_sha"], entry["size_bytes"], limit)
    except (OSError, subprocess.CalledProcessError) as exc:
        record["extraction"] = {
            "status": "error",
            "characters": 0,
            "reason": f"Unable to read Git blob: {type(exc).__name__}: {str(exc)[:300]}",
        }
        record["confidence"] = 0.1
        return record
    if data is None:
        record["extraction"] = {
            "status": "too_large",
            "characters": 0,
            "reason": f"File exceeds the {limit}-byte extraction limit; inspect on demand",
        }
        record["confidence"] = 0.1
        return record
    try:
        if extension in {".md", ".txt", ".json", ".prompt", ".py", ".java", ".patch", ".tsv", ".gltf"}:
            text = data.decode("utf-8-sig", errors="replace")
            return _finish_record(record, text, "text")
        if extension == ".docx":
            text, metadata = _docx_text(data)
            return _finish_record(record, text, "docx", metadata)
        text, metadata = _sdocx_text(data)
        finished = _finish_record(record, text, "sdocx_partial", metadata)
        if not finished["summary"]:
            # A page stream is not a reliable document merely because it can
            # be decoded as UTF-16LE.  Defer it instead of publishing binary
            # identifiers or CJK/Korean noise as a knowledge summary.
            finished["extraction"]["status"] = "deferred"
            finished["extraction"]["reason"] = (
                "SDOCX page streams require a dedicated parser; no reliable text was extracted"
            )
            finished["confidence"] = 0.1
        return finished
    except (zipfile.BadZipFile, KeyError, ValueError, RuntimeError, UnicodeError, ET.ParseError, OSError) as exc:
        record["extraction"] = {
            "status": "error",
            "characters": 0,
            "reason": f"{type(exc).__name__}: {str(exc)[:300]}",
        }
        record["confidence"] = 0.1
        return record


def _statistics(records: list[dict[str, Any]]) -> dict[str, Any]:
    statuses = Counter(record["extraction"]["status"] for record in records)
    extensions = Counter(record["extension"] or "<none>" for record in records)
    projects = Counter(record["project"] for record in records)
    return {
        "records": len(records),
        "content_records": sum(not record["content_markers"]["gitkeep"] for record in records),
        "gitkeep_records": sum(record["content_markers"]["gitkeep"] for record in records),
        "extracted_records": statuses["text"] + statuses["docx"],
        "partial_records": statuses["sdocx_partial"],
        "deferred_records": statuses["deferred"] + statuses["too_large"],
        "unsupported_records": statuses["unsupported"] + statuses["error"],
        "infrastructure_records": statuses["infrastructure"],
        "total_bytes": sum(record["size_bytes"] or 0 for record in records),
        "by_extension": dict(sorted(extensions.items())),
        "by_project": dict(sorted(projects.items())),
        "by_extraction_status": dict(sorted(statuses.items())),
    }


def _new_index(repo: Path, commit: str, tree: str, records: list[dict[str, Any]], include_generated: bool) -> dict[str, Any]:
    records = sorted(records, key=lambda record: record["path"])
    return {
        "schema_version": INDEX_SCHEMA_VERSION,
        "repository": repository_identity(repo),
        "snapshot": {"commit": commit, "tree": tree, "indexer": "tools.knowledge_index"},
        "scope": {
            "generated_outputs_excluded": list(GENERATED_OUTPUTS) if not include_generated else [],
            "note": "Metadata and short excerpts only; original files remain authoritative. Generated indexes are excluded from the source scope.",
        },
        "statistics": _statistics(records),
        "records": records,
    }


def _full_index(repo: Path, ref: str, *, include_generated: bool = False) -> tuple[dict[str, Any], dict[str, Any]]:
    commit = resolve_commit(repo, ref)
    tree = resolve_tree(repo, commit)
    entries = blob_paths(source_tree_entries(repo, commit, include_generated=include_generated))
    records = [make_record(repo, entry, commit) for entry in entries]
    index = _new_index(repo, commit, tree, records, include_generated)
    report = {
        "mode": "full",
        "changed": True,
        "commit": commit,
        "tree": tree,
        "reindexed_count": len(records),
        "reindexed": [record["path"] for record in records],
        "added": [record["path"] for record in records],
        "modified": [],
        "deleted": [],
        "renamed": [],
        "reused": [],
    }
    return index, report


def build_index(repo: Path | str, ref: str = "HEAD", *, include_generated: bool = False) -> tuple[dict[str, Any], dict[str, Any]]:
    """Public full-build API used by the CLI and by maintenance tests."""
    return _full_index(Path(repo).resolve(), ref, include_generated=include_generated)


def diff_changes(repo: Path, old_commit: str, new_commit: str) -> list[tuple[str, str, str | None]]:
    """Parse Git's NUL-separated name-status output, including renames."""
    raw = subprocess.run(
        ["git", "-C", str(repo), "diff", "--name-status", "-z", "--find-renames", old_commit, new_commit, "--"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    ).stdout
    tokens = [token.decode("utf-8", errors="surrogateescape") for token in raw.split(b"\0") if token]
    changes: list[tuple[str, str, str | None]] = []
    index = 0
    while index < len(tokens):
        status = tokens[index]
        index += 1
        if not status:
            continue
        if status[0] in {"R", "C"}:
            if index + 1 >= len(tokens):
                raise ValueError("Malformed rename record from git diff")
            old_path, new_path = tokens[index], tokens[index + 1]
            index += 2
            changes.append((status[0], old_path, new_path))
        else:
            if index >= len(tokens):
                raise ValueError("Malformed path record from git diff")
            path = tokens[index]
            index += 1
            changes.append((status[0], path, None))
    return changes


def update_index(
    repo: Path,
    previous: dict[str, Any],
    ref: str = "HEAD",
    *,
    include_generated: bool = False,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Apply only Git changes since the previous index snapshot."""
    repo = repo.resolve()
    commit = resolve_commit(repo, ref)
    tree = resolve_tree(repo, commit)
    old_snapshot = previous.get("snapshot", {})
    old_commit = old_snapshot.get("commit")
    old_tree = old_snapshot.get("tree")
    if old_commit == commit and old_tree == tree:
        return previous, {"mode": "incremental", "changed": False, "commit": commit, "tree": tree, "reindexed_count": 0, "reindexed": []}
    if old_tree == tree:
        updated = copy.deepcopy(previous)
        updated["snapshot"]["commit"] = commit
        updated["snapshot"]["tree"] = tree
        updated["repository"] = repository_identity(repo)
        return updated, {"mode": "incremental", "changed": False, "snapshot_updated": True, "commit": commit, "tree": tree, "reindexed_count": 0, "reindexed": []}
    if not old_commit:
        return _full_index(repo, commit, include_generated=include_generated)
    try:
        changes = diff_changes(repo, old_commit, commit)
    except (RuntimeError, subprocess.CalledProcessError, ValueError):
        # Shallow clones and missing objects are safe reasons for a full rebuild;
        # never silently leave stale records behind.
        return _full_index(repo, commit, include_generated=include_generated)

    current_entries = blob_paths(source_tree_entries(repo, commit, include_generated=include_generated))
    current_by_path = {entry["path"]: entry for entry in current_entries}
    old_records = {record["path"]: record for record in previous.get("records", [])}
    # Remove records for paths that no longer exist in the source scope.
    stale_paths = set(old_records) - set(current_by_path)
    new_records = {path: record for path, record in old_records.items() if path in current_by_path}
    added: list[str] = []
    modified: list[str] = []
    deleted: list[str] = sorted(stale_paths)
    renamed: list[str] = []
    reindexed: list[str] = []
    reused: list[str] = []

    def process(path: str, previous_record: dict[str, Any] | None, kind: str) -> None:
        entry = current_by_path.get(path)
        if entry is None:
            new_records.pop(path, None)
            return
        before = new_records.get(path)
        record = make_record(repo, entry, commit, previous_record or before)
        new_records[path] = record
        reindexed.append(path)
        if record.get("extraction", {}).get("content_reused"):
            reused.append(path)
        if kind == "added":
            added.append(path)
        elif kind == "modified":
            modified.append(path)

    for status, old_path, new_path in changes:
        if status == "D":
            new_records.pop(old_path, None)
            deleted.append(old_path)
        elif status == "R":
            previous_record = old_records.get(old_path)
            new_records.pop(old_path, None)
            renamed.append(f"{old_path} -> {new_path}")
            process(new_path, previous_record, "modified")
        elif status == "C":
            process(new_path, old_records.get(old_path), "added")
        else:
            kind = "added" if status == "A" else "modified"
            process(old_path, old_records.get(old_path), kind)

    # This also covers a rename/copy or a diff implementation that did not
    # mention a path, without reprocessing records already present.
    for path in sorted(current_by_path):
        if path not in new_records:
            process(path, old_records.get(path), "added")

    # Keep links pointed at the indexed snapshot, but do not re-extract content
    # for unchanged records.
    for path, record in new_records.items():
        entry = current_by_path[path]
        record["github_url"] = github_url(repo, commit, path, "blob")
        if record["blob_sha"] != entry["blob_sha"]:
            # Defensive fallback for an inconsistent diff; reprocess once.
            new_records[path] = make_record(repo, entry, commit, None)
            if path not in reindexed:
                reindexed.append(path)
                modified.append(path)
    index = _new_index(repo, commit, tree, list(new_records.values()), include_generated)
    report = {
        "mode": "incremental",
        "changed": bool(reindexed or deleted or renamed or added or modified),
        "snapshot_updated": True,
        "commit": commit,
        "tree": tree,
        "reindexed_count": len(reindexed),
        "reindexed": sorted(set(reindexed)),
        "added": sorted(set(added)),
        "modified": sorted(set(modified)),
        "deleted": sorted(set(deleted)),
        "renamed": sorted(set(renamed)),
        "reused": sorted(set(reused)),
    }
    return index, report


def inspect_zip(repo: Path, path: str, ref: str = "HEAD") -> dict[str, Any]:
    """Inspect one tracked ZIP on demand, with explicit resource limits.

    This is deliberately separate from routine indexing.  It reports container
    metadata and CRC status without changing the archived file or extracting
    its members into the workspace.
    """
    repo = repo.resolve()
    commit = resolve_commit(repo, ref)
    entries = blob_paths(source_tree_entries(repo, commit, include_generated=True))
    matches = [entry for entry in entries if entry["path"] == path]
    if len(matches) != 1:
        raise ValueError(f"Tracked ZIP path not found at {commit}: {path}")
    entry = matches[0]
    if extension_for(path) != ".zip":
        raise ValueError(f"Not a ZIP path: {path}")
    result: dict[str, Any] = {
        "path": path,
        "commit": commit,
        "blob_sha": entry["blob_sha"],
        "size_bytes": entry["size_bytes"],
        "github_url": github_url(repo, commit, path, "blob"),
        "limits": {
            "file_bytes": MAX_ZIP_BYTES,
            "entries": MAX_ZIP_ENTRIES,
            "uncompressed_bytes": MAX_ZIP_UNCOMPRESSED_BYTES,
            "listed_entries": MAX_ZIP_ENTRY_LIST,
        },
    }
    if entry["size_bytes"] > MAX_ZIP_BYTES:
        result.update({"status": "too_large", "crc_ok": None, "reason": "ZIP exceeds the on-demand file-size limit"})
        return result
    data = _read_blob(repo, entry["blob_sha"], entry["size_bytes"], MAX_ZIP_BYTES)
    if data is None:
        result.update({"status": "too_large", "crc_ok": None, "reason": "ZIP exceeds the on-demand file-size limit"})
        return result
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            infos = archive.infolist()
            total_uncompressed = sum(info.file_size for info in infos)
            result["entries_found"] = len(infos)
            result["entries"] = [
                {
                    "name": info.filename,
                    "file_size": info.file_size,
                    "compressed_size": info.compress_size,
                    "directory": info.is_dir(),
                }
                for info in infos[:MAX_ZIP_ENTRY_LIST]
            ]
            result["entries_truncated"] = len(infos) > MAX_ZIP_ENTRY_LIST
            if len(infos) > MAX_ZIP_ENTRIES or total_uncompressed > MAX_ZIP_UNCOMPRESSED_BYTES:
                result.update(
                    {
                        "status": "deferred",
                        "crc_ok": None,
                        "reason": "ZIP exceeds the on-demand entry or uncompressed-size limit; CRC was not run",
                    }
                )
                return result
            bad_entry = archive.testzip()
            result["crc_ok"] = bad_entry is None
            result["status"] = "ok" if bad_entry is None else "crc_error"
            if bad_entry is not None:
                result["bad_entry"] = bad_entry
    except (zipfile.BadZipFile, RuntimeError, OSError, ValueError, NotImplementedError) as exc:
        result.update({"status": "error", "crc_ok": None, "reason": f"{type(exc).__name__}: {str(exc)[:300]}"})
    return result


def search_index(
    index: dict[str, Any],
    query: str,
    *,
    project: str | None = None,
    topic: str | None = None,
    limit: int = 20,
) -> list[dict[str, Any]]:
    terms = [term for term in normalize_for_search(query).split() if term]
    wanted_project = normalize_for_search(project) if project else None
    wanted_topic = normalize_for_search(topic) if topic else None
    results: list[dict[str, Any]] = []
    for record in index.get("records", []):
        if wanted_project and normalize_for_search(record.get("project", "")) != wanted_project:
            continue
        if wanted_topic and wanted_topic not in {normalize_for_search(value) for value in record.get("topics", [])}:
            continue
        searchable = normalize_for_search(
            " ".join(
                [
                    record.get("path", ""),
                    record.get("title", ""),
                    record.get("summary", ""),
                    record.get("project", ""),
                    record.get("section", ""),
                    " ".join(record.get("keywords", [])),
                    " ".join(record.get("topics", [])),
                    record.get("extension", ""),
                ]
            )
        )
        if terms and not all(term in searchable for term in terms):
            continue
        score = sum(searchable.count(term) for term in terms) if terms else 1
        item = dict(record)
        item["score"] = score
        results.append(item)
    results.sort(key=lambda record: (-record["score"], record["path"]))
    return results[:limit]


def _print_report(report: dict[str, Any], output: str) -> None:
    printable = dict(report)
    reindexed = printable.pop("reindexed", [])
    printable["reindexed_count"] = len(reindexed) if "reindexed_count" not in printable else printable["reindexed_count"]
    printable["output"] = output
    print(json.dumps(printable, ensure_ascii=False, sort_keys=True))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=str(REPOSITORY_ROOT), help="Git repository path")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for name in ("build", "rebuild", "update"):
        sub = subparsers.add_parser(name)
        sub.add_argument("--ref", default="HEAD")
        sub.add_argument("--index", default=DEFAULT_INDEX, help="Index to read (update) or write")
        sub.add_argument("--output", default=None, help="Optional different output path")
        sub.add_argument("--include-generated", action="store_true")
    inspect_parser = subparsers.add_parser("inspect", help="Inspect one tracked ZIP on demand")
    inspect_parser.add_argument("path")
    inspect_parser.add_argument("--ref", default="HEAD")
    inspect_parser.add_argument("--output", default=None, help="Optional JSON report path")
    search_parser = subparsers.add_parser("search")
    search_parser.add_argument("query")
    search_parser.add_argument("--index", default=DEFAULT_INDEX)
    search_parser.add_argument("--project")
    search_parser.add_argument("--topic")
    search_parser.add_argument("--limit", type=int, default=20)
    search_parser.add_argument("--format", choices=("json", "text"), default="text")
    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve()
    if args.command == "inspect":
        try:
            result = inspect_zip(repo, args.path, args.ref)
        except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        if args.output:
            write_json_atomic(args.output, result)
        print(json.dumps(result, ensure_ascii=False, sort_keys=True))
        return 1 if result.get("status") in {"error", "crc_error"} else 0
    if args.command in {"build", "rebuild"}:
        index, report = _full_index(repo, args.ref, include_generated=args.include_generated)
        output = args.output or args.index
        write_json_atomic(output, index)
        _print_report(report, output)
        return 0
    if args.command == "update":
        output = args.output or args.index
        if Path(args.index).exists():
            previous = load_json(args.index)
            index, report = update_index(repo, previous, args.ref, include_generated=args.include_generated)
        else:
            index, report = _full_index(repo, args.ref, include_generated=args.include_generated)
        if report.get("changed") or report.get("snapshot_updated") or not Path(output).exists():
            write_json_atomic(output, index)
        _print_report(report, output)
        return 0
    index = load_json(args.index)
    results = search_index(index, args.query, project=args.project, topic=args.topic, limit=args.limit)
    if args.format == "json":
        print(json.dumps(results, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        for record in results:
            print(f"{record['path']}\t{record.get('project', '')}\t{record.get('confidence', 0):.2f}")
            if record.get("summary"):
                print(f"  {record['summary']}")
            if record.get("github_url"):
                print(f"  {record['github_url']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

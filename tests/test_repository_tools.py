from __future__ import annotations

import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from tools.knowledge_index import (
    build_index,
    inspect_zip,
    search_index,
    update_index,
)
from tools.repository_catalog import build_catalog, verify_catalog
from tools.rkn_common import load_json, write_json_atomic


class GitRepositoryTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.repo = Path(self.temporary.name)
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "RKN Test")

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def git(self, *args: str) -> str:
        result = subprocess.run(
            ["git", "-C", str(self.repo), *args],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        return result.stdout.strip()

    def write(self, relative: str, content: str | bytes) -> Path:
        path = self.repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_text(content, encoding="utf-8")
        return path

    def commit(self, message: str = "test") -> str:
        self.git("add", "-A")
        self.git("commit", "-qm", message)
        return self.git("rev-parse", "HEAD")


class CatalogTests(GitRepositoryTestCase):
    def test_catalog_is_git_backed_utf8_and_deterministic(self) -> None:
        self.write("README.md", "# مستودع تجريبي\n")
        self.write("archive/أرشيف-راكان/الوارد/notes/ملاحظة.txt", "نص عربي")
        self.write("archive/أرشيف-راكان/الوارد/notes/.gitkeep", b"")
        self.write("a.txt", "same bytes")
        self.write("b.txt", "same bytes")
        self.write("docs/knowledge-index.json", "generated metadata")
        commit = self.commit()

        first = build_catalog(self.repo)
        second = build_catalog(self.repo, commit)
        self.assertEqual(first, second)
        self.assertEqual(first["snapshot"]["commit"], commit)
        stats = first["statistics"]
        self.assertEqual(stats["files"], 5)  # generated index is explicitly out of scope
        self.assertEqual(stats["gitkeep_files"], 1)
        self.assertEqual(stats["directories"], 5)
        arabic = next(record for record in first["entries"] if record["path"].endswith("ملاحظة.txt"))
        self.assertEqual(arabic["extension"], ".txt")
        self.assertEqual(arabic["blob_sha"], self.git("rev-parse", f"{commit}:archive/أرشيف-راكان/الوارد/notes/ملاحظة.txt"))
        self.assertTrue(any(record["type"] == "directory" and record["path"].endswith("notes") for record in first["entries"]))
        duplicate_paths = {path for group in first["duplicates"] for path in group["paths"]}
        self.assertIn("a.txt", duplicate_paths)
        self.assertIn("b.txt", duplicate_paths)
        self.assertNotIn("docs/knowledge-index.json", {record["path"] for record in first["entries"]})

        catalog_path = self.repo / "catalog-test.json"
        write_json_atomic(catalog_path, first)
        self.assertTrue(verify_catalog(self.repo, catalog_path)["ok"])

    def test_sdocx_binary_identifiers_are_not_summarized(self) -> None:
        sdocx_buffer = io.BytesIO()
        with zipfile.ZipFile(sdocx_buffer, "w") as archive:
            archive.writestr(
                "page.page",
                b"$83fde890-e8dd-11f1-8b43-7f3024bdb55b"
                + "ز".encode("utf-16le")
                + b"\x00\xff\x01\x02",
            )
        self.write("note.sdocx", sdocx_buffer.getvalue())
        self.commit()
        index, _ = build_index(self.repo)
        record = next(record for record in index["records"] if record["path"] == "note.sdocx")
        self.assertEqual(record["extraction"]["status"], "deferred")
        self.assertEqual(record["summary"], "")
        self.assertIn("reason", record["extraction"])
        self.assertFalse(any("83fde" in word for word in record["keywords"]))

    def test_docx_and_sdocx_have_bounded_text_extraction(self) -> None:
        document_xml = """<?xml version='1.0' encoding='UTF-8'?>
        <w:document xmlns:w='http://schemas.openxmlformats.org/wordprocessingml/2006/main'>
          <w:body><w:p><w:r><w:t>مشروع راكان والذكاء الاصطناعي</w:t></w:r></w:p></w:body>
        </w:document>"""
        docx_buffer = io.BytesIO()
        with zipfile.ZipFile(docx_buffer, "w") as archive:
            archive.writestr("word/document.xml", document_xml)
        self.write("guide.docx", docx_buffer.getvalue())

        sdocx_buffer = io.BytesIO()
        with zipfile.ZipFile(sdocx_buffer, "w") as archive:
            archive.writestr(
                "page.page",
                "ملاحظة عربية عن الذكاء الاصطناعي".encode("utf-16le") + b"\x00\xff\x01\x02",
            )
        self.write("note.sdocx", sdocx_buffer.getvalue())
        self.write("container.zip", b"not opened by the indexer")
        self.commit()

        index, _ = build_index(self.repo)
        records = {record["path"]: record for record in index["records"]}
        self.assertEqual(records["guide.docx"]["extraction"]["status"], "docx")
        self.assertIn("راكان", records["guide.docx"]["summary"])
        self.assertEqual(records["note.sdocx"]["extraction"]["status"], "sdocx_partial")
        self.assertIn("ملاحظة", records["note.sdocx"]["summary"])
        self.assertEqual(records["container.zip"]["extraction"]["status"], "deferred")
        results = search_index(index, "الذكاء الاصطناعي")
        self.assertIn("guide.docx", {record["path"] for record in results})

    def test_zip_inspection_is_explicit_and_on_demand(self) -> None:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as archive:
            archive.writestr("notes/readme.txt", "محتوى ZIP")
        self.write("valid.zip", buffer.getvalue())
        self.write("invalid.zip", b"not a zip")
        self.commit()
        valid = inspect_zip(self.repo, "valid.zip")
        self.assertEqual(valid["status"], "ok")
        self.assertTrue(valid["crc_ok"])
        self.assertEqual(valid["entries"][0]["name"], "notes/readme.txt")
        invalid = inspect_zip(self.repo, "invalid.zip")
        self.assertEqual(invalid["status"], "error")
        self.assertIsNone(invalid["crc_ok"])


class IncrementalIndexTests(GitRepositoryTestCase):
    def test_noop_change_rename_delete_and_full_rebuild(self) -> None:
        self.write("notes/أولي.md", "مشروع راكان والذكاء الاصطناعي")
        self.write("notes/other.txt", "معلومة أخرى")
        self.write("container.zip", b"zip bytes")
        first_commit = self.commit("initial")
        first, _ = build_index(self.repo)
        first_paths = {record["path"] for record in first["records"]}
        self.assertEqual(first_paths, {"notes/أولي.md", "notes/other.txt", "container.zip"})

        with patch("tools.knowledge_index.make_record", wraps=__import__("tools.knowledge_index", fromlist=["make_record"]).make_record) as mocked:
            unchanged, report = update_index(self.repo, first)
        self.assertFalse(report["changed"])
        self.assertEqual(report["reindexed_count"], 0)
        mocked.assert_not_called()
        self.assertEqual(unchanged, first)

        self.write("notes/أولي.md", "تعديل جديد عن المشاريع")
        second_commit = self.commit("modify one")
        second, report = update_index(self.repo, first)
        self.assertEqual(report["reindexed"], ["notes/أولي.md"])
        second_records = {record["path"]: record for record in second["records"]}
        self.assertEqual(second_records["notes/أولي.md"]["last_indexed_commit"], second_commit)
        self.assertEqual(second_records["notes/other.txt"]["last_indexed_commit"], first_commit)
        self.assertIn("تعديل", second_records["notes/أولي.md"]["summary"])

        os.rename(self.repo / "notes/other.txt", self.repo / "notes/renamed.txt")
        third_commit = self.commit("rename")
        with patch("tools.knowledge_index._read_blob", side_effect=AssertionError("rename must reuse content")):
            third, report = update_index(self.repo, second)
        third_records = {record["path"]: record for record in third["records"]}
        self.assertNotIn("notes/other.txt", third_records)
        self.assertIn("notes/renamed.txt", third_records)
        self.assertIn("notes/renamed.txt", report["reused"])
        self.assertEqual(third_records["notes/renamed.txt"]["last_indexed_commit"], third_commit)

        os.unlink(self.repo / "notes/أولي.md")
        fourth_commit = self.commit("delete")
        fourth, report = update_index(self.repo, third)
        fourth_records = {record["path"]: record for record in fourth["records"]}
        self.assertNotIn("notes/أولي.md", fourth_records)
        self.assertIn("notes/أولي.md", report["deleted"])

        rebuilt, _ = build_index(self.repo)
        self.assertEqual({record["path"] for record in rebuilt["records"]}, set(fourth_records))
        self.assertEqual(rebuilt["snapshot"]["commit"], fourth_commit)
        self.assertNotEqual(first_commit, fourth_commit)

    def test_cli_search_and_atomic_output(self) -> None:
        self.write("notes/topic.md", "الذكاء الاصطناعي في راكان")
        self.commit()
        output = self.repo / "generated-index.json"
        # Build at HEAD before adding the generated output, matching production use.
        subprocess.run(
            [sys.executable, "-m", "tools.knowledge_index", "--repo", str(self.repo), "build", "--output", str(output)],
            cwd=Path(__file__).resolve().parents[1],
            check=True,
            stdout=subprocess.PIPE,
            text=True,
        )
        result = subprocess.run(
            [sys.executable, "-m", "tools.knowledge_index", "search", "الذكاء", "--index", str(output), "--format", "json"],
            cwd=Path(__file__).resolve().parents[1],
            check=True,
            stdout=subprocess.PIPE,
            text=True,
        )
        records = json.loads(result.stdout)
        self.assertEqual([record["path"] for record in records], ["notes/topic.md"])
        self.assertTrue(output.is_file())
        self.assertFalse(list(self.repo.glob("*.tmp")))

    def test_search_filters_project_and_topic(self) -> None:
        self.write("Rakan/المشاريع.md", "خطة مشروع راكان")
        self.write("notes/other.txt", "ملاحظة مستقلة")
        self.commit()
        index, _ = build_index(self.repo)
        results = search_index(index, "راكان", project="Rakan")
        self.assertEqual([record["path"] for record in results], ["Rakan/المشاريع.md"])
        self.assertEqual(search_index(index, "راكان", project="other"), [])


if __name__ == "__main__":
    unittest.main()

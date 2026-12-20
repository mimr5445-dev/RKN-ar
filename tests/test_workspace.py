from __future__ import annotations

import hashlib
import unittest
from pathlib import Path

from tools.archive_verification import verify_archive
from tools.knowledge_index import build_index
from tools.rkn_common import load_json
from tools.repository_catalog import verify_catalog


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs/archive-manifest.tsv"
CATALOG = ROOT / "docs/repository-catalog.json"
INDEX = ROOT / "docs/knowledge-index.json"
SOURCE_ROOT = ROOT / "archive/أرشيف-راكان/الوارد"


class WorkspaceArtifactTests(unittest.TestCase):
    def test_archive_manifest_still_matches_every_source_file(self) -> None:
        rows = []
        for line in MANIFEST.read_text(encoding="utf-8").splitlines()[1:]:
            if line:
                path, size, sha256 = line.split("\t")
                rows.append((path, int(size), sha256))
        self.assertEqual(len(rows), 144)
        self.assertEqual(sum(size for _, size, _ in rows), 149_202_114)
        manifest_paths = {path for path, _, _ in rows}
        actual_paths = {
            path.relative_to(ROOT).as_posix()
            for path in SOURCE_ROOT.rglob("*")
            if path.is_file() and path.name != ".gitkeep"
        }
        self.assertEqual(manifest_paths, actual_paths)
        for relative, expected_size, expected_sha in rows:
            path = ROOT / relative
            digest = hashlib.sha256()
            with path.open("rb") as handle:
                for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                    digest.update(chunk)
            self.assertEqual(path.stat().st_size, expected_size, relative)
            self.assertEqual(digest.hexdigest(), expected_sha, relative)

    def test_archive_verification_checks_git_blobs_and_zip_crc(self) -> None:
        report = verify_archive(ROOT)
        self.assertTrue(report["ok"], report)
        self.assertEqual(report["manifest"]["records"], 144)
        self.assertEqual(report["manifest"]["bytes"], 149_202_114)
        self.assertEqual(report["archive_content"]["files"], 144)
        self.assertEqual(report["zip"]["count"], 64)
        self.assertEqual(report["zip"]["status_counts"], {"ok": 64})

    def test_saved_catalog_verifies_against_its_snapshot(self) -> None:
        if not CATALOG.exists():
            self.skipTest("Generate the catalog before running workspace artifact tests")
        result = verify_catalog(ROOT, CATALOG)
        self.assertTrue(result["ok"], result)

    def test_saved_index_is_reproducible_from_its_snapshot(self) -> None:
        if not INDEX.exists():
            self.skipTest("Generate the index before running workspace artifact tests")
        saved = load_json(INDEX)
        commit = saved["snapshot"]["commit"]
        expected, _ = build_index(ROOT, commit)
        self.assertEqual(saved["records"], expected["records"])
        self.assertEqual(saved["statistics"], expected["statistics"])


if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from tools.repository_registry import (
    RegistryError,
    build_registry_indexes,
    load_registry,
    query_registry,
    verify_registry_indexes,
)
from tools.rkn_common import write_json_atomic


class RegistryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.registry_path = self.root / "registry/docs/repository-registry.json"
        self.registry_path.parent.mkdir(parents=True)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def make_repo(self, directory: str, text: str) -> tuple[Path, str]:
        repo = self.root / directory
        repo.mkdir()
        subprocess.run(["git", "-C", str(repo), "init", "-q"], check=True)
        subprocess.run(["git", "-C", str(repo), "config", "user.email", "test@example.invalid"], check=True)
        subprocess.run(["git", "-C", str(repo), "config", "user.name", "Registry Test"], check=True)
        path = repo / "notes/topic.md"
        path.parent.mkdir()
        path.write_text(text, encoding="utf-8")
        subprocess.run(["git", "-C", str(repo), "add", "-A"], check=True)
        subprocess.run(["git", "-C", str(repo), "commit", "-qm", "fixture"], check=True)
        commit = subprocess.run(
            ["git", "-C", str(repo), "rev-parse", "HEAD"],
            check=True,
            stdout=subprocess.PIPE,
            text=True,
        ).stdout.strip()
        return repo, commit

    def entry(self, name: str, repo: Path, commit: str) -> dict:
        return {
            "name": name,
            "github_url": f"https://github.com/example/{name}",
            "default_branch": "main",
            "purpose": "Temporary Git fixture for registry tests",
            "local_checkout": str(repo),
            "sections": [{"path": "notes", "kind": "content", "description": "Fixture notes"}],
            "agent_guide": "AGENTS.md",
            "catalog": "docs/repository-catalog.json",
            "index": "docs/knowledge-index.json",
            "latest_indexed_commit": commit,
        }

    def write_registry(self, entries: list[dict]) -> None:
        write_json_atomic(
            self.registry_path,
            {"schema_version": "1.0", "repositories": entries, "rules": {}},
        )

    def test_independent_indexes_and_multi_repository_provenance(self) -> None:
        alpha, alpha_commit = self.make_repo("alpha", "مشروع مشترك عن راكان")
        beta, beta_commit = self.make_repo("beta", "مشروع مشترك عن البرمجة")
        entries = [self.entry("alpha", alpha, alpha_commit), self.entry("beta", beta, beta_commit)]
        self.write_registry(entries)
        reports = build_registry_indexes(self.registry_path)
        self.assertEqual(len(reports), 2)
        self.assertTrue((alpha / "docs/knowledge-index.json").is_file())
        self.assertTrue((beta / "docs/knowledge-index.json").is_file())

        results = query_registry("مشترك", registry_path=self.registry_path)
        self.assertEqual({result["repository"] for result in results}, {"alpha", "beta"})
        for result in results:
            self.assertEqual(result["source"]["repository"], result["repository"])
            self.assertTrue(result["source"]["blob_sha"])
            self.assertTrue(result["registry_index"].endswith("docs/knowledge-index.json"))

        alpha_only = query_registry("مشترك", registry_path=self.registry_path, repository="alpha")
        self.assertEqual({result["repository"] for result in alpha_only}, {"alpha"})
        verified = verify_registry_indexes(self.registry_path)
        self.assertEqual({result["repository"] for result in verified}, {"alpha", "beta"})
        self.assertTrue(all(result["ok"] for result in verified))

    def test_rebuilding_one_repository_does_not_copy_the_other_index(self) -> None:
        alpha, alpha_commit = self.make_repo("alpha", "مشترك قديم")
        beta, beta_commit = self.make_repo("beta", "مشترك ثابت")
        entries = [self.entry("alpha", alpha, alpha_commit), self.entry("beta", beta, beta_commit)]
        self.write_registry(entries)
        build_registry_indexes(self.registry_path)
        beta_index_before = (beta / "docs/knowledge-index.json").read_bytes()

        (alpha / "notes/topic.md").write_text("مشترك جديد", encoding="utf-8")
        subprocess.run(["git", "-C", str(alpha), "add", "-A"], check=True)
        subprocess.run(["git", "-C", str(alpha), "commit", "-qm", "change alpha"], check=True)
        new_commit = subprocess.run(
            ["git", "-C", str(alpha), "rev-parse", "HEAD"],
            check=True,
            stdout=subprocess.PIPE,
            text=True,
        ).stdout.strip()
        build_registry_indexes(self.registry_path, repository="alpha")
        self.assertEqual((beta / "docs/knowledge-index.json").read_bytes(), beta_index_before)
        self.assertIn("جديد", (alpha / "docs/knowledge-index.json").read_text(encoding="utf-8"))

        entries[0]["latest_indexed_commit"] = new_commit
        self.write_registry(entries)
        self.assertTrue(all(item["ok"] for item in verify_registry_indexes(self.registry_path)))

    def test_registry_requires_a_real_local_checkout_field(self) -> None:
        entry = {
            "name": "not-registered",
            "github_url": "https://github.com/example/not-registered",
            "default_branch": "main",
            "purpose": "missing checkout must not be accepted",
            "sections": [{"path": "notes", "kind": "content", "description": "fixture"}],
            "agent_guide": "AGENTS.md",
            "catalog": "docs/repository-catalog.json",
            "index": "docs/knowledge-index.json",
        }
        self.write_registry([entry])
        with self.assertRaises(RegistryError):
            load_registry(self.registry_path)


if __name__ == "__main__":
    unittest.main()

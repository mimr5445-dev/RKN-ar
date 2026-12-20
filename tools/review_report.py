"""Generate a Git-backed review report without inventing validation results.

Example:
    python3 -m tools.review_report --base ee9c280 --head HEAD --output - \
        --validation "python3 -m unittest discover -s tests -v"
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from .rkn_common import REPOSITORY_ROOT, repository_identity, resolve_commit, resolve_tree


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return result.stdout


def make_report(repo: Path, base: str, head: str, validation: str = "", notes: str = "") -> str:
    repo = repo.resolve()
    old_commit = resolve_commit(repo, base)
    new_commit = resolve_commit(repo, head)
    new_tree = resolve_tree(repo, new_commit)
    identity = repository_identity(repo)
    changes = _git(repo, "diff", "--name-status", "--find-renames", old_commit, new_commit, "--").splitlines()
    stat = _git(repo, "diff", "--stat", old_commit, new_commit, "--").strip()
    lines = [
        "# تقرير مراجعة المستودع",
        "",
        f"- المستودع: `{identity['name']}`",
        f"- commit السابق: `{old_commit}`",
        f"- commit الحالي: `{new_commit}`",
        f"- tree الحالي: `{new_tree}`",
        "",
        "## التغييرات في Git",
        "",
    ]
    if changes:
        lines.extend(["| الحالة | المسار |", "| --- | --- |"])
        for change in changes:
            status, _, path = change.partition("\t")
            lines.append(f"| `{status}` | `{path}` |")
    else:
        lines.append("لا توجد تغييرات بين اللقطتين.")
    lines.extend(["", "### ملخص diff", "", "```text", stat or "(empty)", "```", "", "## التحقق", ""])
    if validation:
        lines.append(validation)
    else:
        lines.append("لم تُسجّل نتائج تحقق بعد؛ أكمل هذا الحقل قبل الإغلاق.")
    lines.extend(["", "## المخاطر وحدود الفحص", ""])
    lines.append(notes or "لم تُدوّن مخاطر إضافية؛ راجع حدود ZIP وSDOCX والملفات الثنائية عند الحاجة.")
    lines.extend([
        "",
        "## Linear وGitHub",
        "",
        "- أضف معرّفات المهام المحدثة ورابط commit/PR هنا.",
        "- لا تعتبر المهمة مكتملة قبل دليل قبول ونتيجة تحقق قابلة للتكرار.",
        "",
        "## الخطوة التالية",
        "",
        "- حدّد الإجراء أو المراجعة المطلوبة.",
        "",
    ])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=str(REPOSITORY_ROOT))
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--output", default="-", help="Output Markdown path, or - for stdout")
    parser.add_argument("--validation", default="")
    parser.add_argument("--notes", default="")
    args = parser.parse_args(argv)
    report = make_report(Path(args.repo), args.base, args.head, args.validation, args.notes)
    if args.output == "-":
        print(report, end="")
    else:
        destination = Path(args.output)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(report, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Deterministic structural evaluator for portable AI skill directories."""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "Mission", "Workflow", "Verify", "Deliver"
]
WEIGHTS = {
    "metadata": 15,
    "purpose_scope": 15,
    "activation": 15,
    "workflow": 15,
    "contracts": 10,
    "failure": 10,
    "testing": 15,
    "maintainability": 5,
}

def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return ""

def frontmatter(text: str) -> str:
    if not text.startswith("---\n"):
        return ""
    end = text.find("\n---", 4)
    return text[4:end] if end >= 0 else ""

def evaluate(skill_dir: Path):
    skill_file = skill_dir / "SKILL.md"
    content = read_text(skill_file)
    fm = frontmatter(content)
    findings = []
    scores = {k: 0 for k in WEIGHTS}

    if not content:
        return 0, {"metadata": 0}, ["ERROR: SKILL.md missing, unreadable, or empty."]

    # Metadata
    if fm and re.search(r"(?m)^name:\s*[a-z0-9-]+\s*$", fm) and re.search(r"(?m)^description:\s*\S", fm):
        scores["metadata"] = 5
    else:
        findings.append("Metadata: expected YAML frontmatter with valid name and non-empty description.")

    low = content.lower()
    # Purpose and scope
    purpose_signals = ["mission", "purpose", "responsibility", "scope"]
    scores["purpose_scope"] = 5 if sum(x in low for x in purpose_signals) >= 3 else 3 if sum(x in low for x in purpose_signals) >= 2 else 0
    # Activation
    trigger_signals = ["activate", "trigger", "when to use", "do not activate"]
    scores["activation"] = 5 if sum(x in low for x in trigger_signals) >= 3 else 3 if sum(x in low for x in trigger_signals) >= 2 else 0
    # Workflow
    workflow_signals = ["discover", "design", "implement", "verify", "deliver"]
    scores["workflow"] = 5 if sum(x in low for x in workflow_signals) >= 4 else 3 if sum(x in low for x in workflow_signals) >= 2 else 0
    # Contracts
    contract_signals = ["input", "output", "tools", "permissions"]
    scores["contracts"] = 5 if sum(x in low for x in contract_signals) >= 3 else 3 if sum(x in low for x in contract_signals) >= 2 else 0
    # Failure handling
    failure_signals = ["failure", "recovery", "error", "unavailable"]
    scores["failure"] = 5 if sum(x in low for x in failure_signals) >= 3 else 3 if sum(x in low for x in failure_signals) >= 2 else 0
    # Testing
    test_signals = ["test", "pass criteria", "scenario", "regression"]
    scores["testing"] = 5 if sum(x in low for x in test_signals) >= 3 else 3 if sum(x in low for x in test_signals) >= 2 else 0
    # Maintainability and resources
    resource_dirs = [skill_dir / "references", skill_dir / "scripts", skill_dir / "tests"]
    present = sum(p.exists() and any(p.iterdir()) for p in resource_dirs)
    scores["maintainability"] = 5 if present >= 2 else 3 if present == 1 else 0

    for section in REQUIRED_SECTIONS:
        if not re.search(rf"(?im)^#+\s+.*{re.escape(section)}", content):
            findings.append(f"Missing or unclear section: {section}.")

    # Broken relative markdown links
    for target in re.findall(r"\]\(([^)]+)\)", content):
        if "://" not in target and not target.startswith("#"):
            if not (skill_dir / target).exists():
                findings.append(f"Broken relative link: {target}")

    # Basic anti-pattern warnings
    if re.search(r"(?i)\b(always|never)\b", content) and len(content) > 18000:
        findings.append("Review absolute rules in a long skill for over-broad or conflicting instructions.")
    if re.search(r"(?i)(api[_ -]?key|password|secret)\s*[:=]\s*['\"]?\S+", content):
        findings.append("Potential hard-coded secret detected; inspect manually.")

    weighted = sum(WEIGHTS[k] * scores[k] / 5 for k in WEIGHTS)
    score = round(weighted)
    if score >= 90:
        band = "strong structural candidate"
    elif score >= 75:
        band = "usable draft; review weak areas"
    elif score >= 60:
        band = "substantial gaps"
    else:
        band = "redesign recommended"
    findings.insert(0, f"Structural score: {score}/100 ({band}).")
    findings.append("This score is not a runtime behavior test or proof of platform compatibility.")
    return score, scores, findings

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_dir", nargs="?", default=".", help="Path to skill directory")
    args = parser.parse_args()
    path = Path(args.skill_dir).expanduser().resolve()
    score, _, findings = evaluate(path)
    print(f"Skill directory: {path}")
    for item in findings:
        print(f"- {item}")
    print(f"Final structural score: {score}/100")
    return 0 if score >= 75 else 1

if __name__ == "__main__":
    sys.exit(main())

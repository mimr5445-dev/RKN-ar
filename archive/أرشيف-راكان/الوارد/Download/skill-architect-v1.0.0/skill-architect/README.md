# Skill Architect

A portable skill-engineering starter kit for designing, building, auditing, and testing AI skills.

## Contents

- `SKILL.md` — primary operating instructions.
- `references/skill-design-patterns.md` — architecture and authoring guidance.
- `references/quality-rubric.md` — weighted review rubric.
- `scripts/evaluate_skill.py` — deterministic structural evaluator.
- `tests/scenarios.json` — scenario suite template for behavioral testing.

## Compatibility

This package uses a portable Agent Skills-style layout. Individual runtimes may impose
additional metadata, file placement, tool, or packaging requirements. Check the target
runtime's official documentation before installation. This package does not install itself
into any model or alter model weights.

## Evaluate a skill

Python 3.9+:

```bash
python scripts/evaluate_skill.py /path/to/skill-directory
```

Evaluate this package itself:

```bash
python scripts/evaluate_skill.py .
```

The evaluator checks structure and instruction quality signals. It does not execute an
AI agent or prove that the skill behaves correctly. Use `tests/scenarios.json` to run
behavioral tests in the target agent/runtime.

## Recommended workflow

1. Define the use case and target runtime.
2. Adapt `SKILL.md` and add only necessary resources.
3. Run the structural evaluator.
4. Execute scenario tests with the actual agent.
5. Fix failures and rerun tests.
6. Record the tested runtime/version and evidence before release.

# Skill Quality Rubric

Score each category from 0 to 5, then multiply by its weight / 5.

| Category | Weight | 0 | 3 | 5 |
|---|---:|---|---|---|
| Purpose and scope | 15 | Missing | Mostly clear | Precise, bounded, useful |
| Activation | 15 | Generic or absent | Usable but broad | Strong positive and negative boundaries |
| Workflow | 15 | No procedure | Partial sequence | Complete, actionable decision flow |
| Inputs and outputs | 10 | Undefined | Partly specified | Explicit contracts and examples |
| Tools and permissions | 10 | Invented/unsafe | Some contracts | Verified contracts and side-effect controls |
| Failure handling | 10 | Absent | Common failures | Recovery paths and safe stopping |
| Testing | 15 | No tests | Basic happy path | Positive, negative, edge, and risk cases |
| Maintainability | 10 | Fragile | Adequate | Modular, minimal, documented |

## Interpretation

- 90–100: strong candidate; still requires runtime scenario tests.
- 75–89: usable draft; address weak categories before broad deployment.
- 60–74: substantial gaps; revise architecture or instructions.
- Below 60: redesign recommended.

## Critical failures

Regardless of numeric score, do not release when:
- the skill claims unavailable tools or capabilities;
- destructive actions lack authorization controls;
- secrets or private data are exposed;
- core trigger conditions are missing;
- tests are fabricated or represented as executed when they were not;
- platform compatibility is claimed without evidence.

## Evaluation record

Record evaluator version, target runtime, date, test cases, observed outputs, pass/fail
decisions, and known limitations.

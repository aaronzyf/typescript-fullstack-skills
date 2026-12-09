---
name: testing-standards
description: Red-first tests, boundary coverage, mocking at the abstraction layer, reproduce-before-fix, coverage as a diagnostic, and restrictions on how agents may change tests. Load when writing, running, or judging tests.
metadata:
  short-description: Apply testing conventions
---

# Testing Standards

Apply this skill together with [development-standards](../development-standards/SKILL.md). Do not add conventions beyond the user's stated rules.

## Test Value

- A test is accepted only after it has been observed to fail. Write the test, break the behavior it protects, confirm it turns red, then restore the code.
- Do not accept a test whose only evidence of correctness is that it passes on the first run.

## What to Test

- Test at boundaries rather than by file. Three boundaries are mandatory: external input such as request payloads, forms, and third-party callbacks; persistence such as database reads, writes, and migrations; and every third-party adapter.
- Add one test per module that performs a pure calculation or transformation.
- End-to-end tests cover only the paths that move money or change permissions. Keep them between one and three, and do not enumerate the full user journey.

## Mocking Boundary

- Mock only at the abstraction layer. Business code runs against real implementations, and test doubles live inside the adapter that implements the abstraction.
- Do not mock a third-party library from inside business code. If a test needs that, the abstraction boundary is missing and must be added first.

## Regression

- Fix a defect by writing a test that reproduces it before changing the implementation. The reproduction must fail on the current code.
- If a defect cannot be reproduced by a test, record the reason in the commit message instead of skipping the step silently.

## Requirements Traceability

- Every acceptance criterion in the requirements document maps to at least one test.
- A criterion that cannot be expressed as a test is removed from the requirements document rather than left unverified.

## Coverage

- Coverage is a diagnostic, not a target. Use it only to find files that no test touches, prioritizing migrations and code that handles money or permissions.
- Do not add tests to raise a coverage number, and do not set a coverage threshold as a release gate.

## Agent Restrictions

- Do not change an assertion to make a failing test pass.
- Do not commit `.skip`, `.only`, or commented-out tests.
- Do not delete or weaken an existing test to make a change land.
- When a test fails, state the cause of the failure before changing any code. A failure caused by the environment is reported as an environment failure, not worked around by editing the test.

## Single Verification Entry

- One command runs the complete verification: type check, lint, tests, and generated API documentation. It behaves identically locally and in CI.

```json
{
  "scripts": {
    "typecheck": "tsc --noEmit",
    "lint": "eslint .",
    "test": "vitest run",
    "docs": "typedoc",
    "verify": "pnpm typecheck && pnpm lint && pnpm test && pnpm docs"
  }
}
```

- The documentation build is part of verification, so a comment that no longer builds into documentation fails the run instead of drifting.

- Do not provide a second way to run tests. If a check cannot run under that single command, the check does not exist yet.
- For repositories organized as a workspace, the same command delegates to every subproject instead of being duplicated per subproject.

## Related Skills

- Release, CI, and environment conventions: [deployment-standards](../deployment-standards/SKILL.md).

---
name: preprod-rigor
description: >-
  Enforces high-leverage pre-production verification gates that AI models typically
  skip: mutation testing, property-based and fuzz testing, contract testing, strict
  static analysis, lightweight formal verification, benchmarks, and UI/accessibility
  gates across TypeScript/React, React Native, Node.js, Python, and IaC.
---

# Pre-Production Rigor

AI-generated unit tests often mirror the implementation's assumptions and miss edge
cases. Use these deterministic gates to prove correctness before code leaves pre-prod.

## 1. Static Analysis & Lint Gates (Zero-Tolerance Baseline)

Run strict typechecking and linting before any test suite:
* **TypeScript / React / RN / Node:** `tsc --noEmit` (with `strict: true`) + ESLint (include complexity and security plugins).
* **Python:** `ruff check` + `mypy` or `pyright` in strict mode.
* **IaC / YAML:** `tflint` / `terraform validate` (Terraform), `yamllint`, and `actionlint` (for GitHub Actions).

## 2. Property-Based & Fuzz Testing (Kill Edge-Case Blind Spots)

Required for parsers, state reducers, pricing/math, validation, and data transforms:
* **TS / JS (React, RN, Node):** Use `fast-check` to assert invariants across arbitrary inputs (e.g., round-trip serialization, idempotency, bounds).
* **Python:** Use `hypothesis` (`@given(...)`) for invariants and `atheris` for fuzzing native/parsing boundaries.
* **Rule:** Never test only 2–3 hardcoded examples on non-trivial pure logic; write at least one invariant property.

## 3. Mutation Testing (Prove Your Tests Actually Catch Bugs)

High line coverage does not mean high fault detection. On High/Critical modules:
* **TS / JS / Node / React:** Run StrykerJS (`npx stryker run`) scoped to the changed files.
* **Python:** Run `mutmut run --paths-to-mutate=<changed_module>`.
* **Target:** Aim for >= 80% mutation score on critical business logic. Inspect surviving mutants—each survivor is either dead code or a missing assertion.

## 4. Contract & Schema Testing (Frontend ↔ Backend Boundaries)

Prevent silent drift between React/React Native clients and Node.js/Python APIs:
* **Schema-first:** Share or generate types from OpenAPI / JSON Schema / Zod (TS) / Pydantic (Python).
* **Provider validation:** Run `schemathesis` against Python/Node OpenAPI specs to fuzz-test API contracts automatically.
* **Consumer/Provider:** Use Pact or strict contract tests whenever a payload changes.

## 5. Lightweight Formal Verification & State Machines

For concurrency, money movement, auth flows, or multi-step checkouts:
* Model states explicitly (e.g., XState or discriminated unions / branded types in TS; `Enum` + transition table in Python) so illegal states are unrepresentable.
* For distributed/concurrent protocols, document invariants or verify a small TLA+ / Alloy spec before implementation.

## 6. Benchmarks, UI/UX & Accessibility Gates

* **Performance / Benchmarks:** Use `vitest bench` / `tinybench` (TS/Node) or `pytest-benchmark` (Python) for hot paths; Reassure for React Native render regressions.
* **Web UI / Usability:** Run Playwright end-to-end acceptance + `@axe-core/playwright` accessibility checks.
* **Mobile (React Native):** Run Maestro or Detox critical-path flows + accessibility label checks.

## Portable CI Template

Use [examples/ci-preprod-gates.yml](./examples/ci-preprod-gates.yml) as a portable YAML reference to translate into your CI/CD provider.

## Validation

Confirm all executed gates exit `0`, record the mutation score and any surviving mutants, and include the exact commands in the Human Review Brief.

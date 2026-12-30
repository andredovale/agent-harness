---
name: preprod-rigor
description: >-
  Enforces high-leverage pre-production verification gates that AI models typically
  skip: static analysis, property-based and fuzz testing, mutation testing, contract
  testing, lightweight formal verification, benchmarks, and UI/accessibility checks
  across any language or platform.
---

# Pre-Production Rigor

AI-generated unit tests often mirror implementation assumptions. Use these gates to
prove correctness before code leaves pre-production. See [matrix.md](../ai-safety-net/references/matrix.md)
for language-specific tools.

## Gates

1. **Strict static analysis & lint:** Zero warnings on typechecking, linting, and IaC/CI syntax validation before running deeper suites.
2. **Property-based & fuzz testing:** Required for parsers, reducers, math/pricing, validation, and transforms. Assert invariants (round-trip, idempotency, bounds) across generated/malformed inputs—never rely only on 2–3 hardcoded examples.
3. **Mutation testing:** On High/Critical logic, mutate the changed module(s) to prove tests actually catch faults (target >= 80% mutation score). Each surviving mutant is dead code or a missing assertion.
4. **Contract & schema testing:** Validate API, event, and client/server boundaries against a shared schema (OpenAPI, Protobuf, JSON Schema, consumer/provider contracts). Fuzz contracts against the spec where possible.
5. **Lightweight formal verification:** For concurrency, billing, auth, or multi-step workflows, make illegal states unrepresentable (explicit state machines / discriminated types). Verify distributed/concurrent protocols with a small formal spec when stakes justify it.
6. **Benchmarks & UI/a11y acceptance:** Benchmark hot paths for regressions. For user-facing UI (web/mobile), run automated critical-path acceptance flows and accessibility checks.

## Portable CI Template

Adapt [examples/ci-preprod-gates.yml](./examples/ci-preprod-gates.yml) to your CI/CD provider and language toolchain.

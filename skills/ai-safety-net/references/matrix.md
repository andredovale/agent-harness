# Safety Net Tool Matrix

Language- and platform-specific tool suggestions for each gate in the safety net.
Use whatever equivalent is idiomatic in the target repository.

## Pre-Production (`preprod-rigor` + `security-threat-gate`)

| Stack | Static / Lint | Property & Fuzz | Mutation | Contracts / Schemas | Perf / Bench | Security / SAST |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TS / JS (Web & Node)** | `tsc --noEmit`, ESLint | `fast-check`, Jazzer.js | StrykerJS | OpenAPI, Zod, Pact | `vitest bench`, `tinybench`, Lighthouse | Semgrep, `npm audit` |
| **Mobile (RN / Native)** | Typecheck + platform lint | Property tests on pure state/parsers | StrykerJS / platform eq. | OpenAPI / shared schema | Reassure, startup/FPS profiler | Semgrep, secure storage & deep-link checks |
| **Python** | `ruff`, `mypy`/`pyright` | `hypothesis`, `atheris` | `mutmut` | Pydantic, Schemathesis | `pytest-benchmark` | Semgrep, Bandit, `pip-audit` |
| **Go** | `go vet`, `golangci-lint` | `testing/quick`, `go test -fuzz` | `gremlins` / `go-mutesting` | OpenAPI, Protobuf/Buf | `go test -bench` | `govulncheck`, `gosec`, Semgrep |
| **Rust** | `cargo clippy`, `cargo check` | `proptest`, `cargo-fuzz` | `cargo-mutants` | Serde/JSON Schema, Protobuf | `criterion` | `cargo audit`, `cargo deny` |
| **JVM (Java / Kotlin)** | SpotBugs, Error Prone, ktlint | jqwik, Jazzer | PITest | OpenAPI, Pact, Protobuf | JMH | Semgrep, Dependency-Check |
| **.NET (C#)** | Roslyn analyzers | FsCheck, SharpFuzz | Stryker.NET | OpenAPI, Pact | BenchmarkDotNet | Semgrep, `dotnet list package --vulnerable` |
| **SQL / Databases** | Migration linter, `EXPLAIN` | Seeded edge-case data | — | Backward-compat schema diff | Query plan benchmarks | Least-privilege roles, parameterized queries |
| **IaC / CI** | `tflint`, `actionlint`, `yamllint` | Policy-as-code tests | — | Output/state schema checks | Plan/apply timing | Checkov, Trivy, OPA/Conftest |

## Deploy, Release & Post-Release (`prod-deploy-release` + `post-release-observability`)

| Gate | Stack-Agnostic Pattern |
| :--- | :--- |
| **Config tests** | Schema-validate all env/config at startup; dry-run/plan IaC and fail on unexpected destructive diffs. |
| **DB migrations** | Expand-and-contract (additive first, backfill, switch reads/writes, drop later); verify rollback. |
| **Load & soak** | `k6` / `locust` / `hey` against staging or canary; sustained soak for memory/connection leaks. |
| **Shadowing / tap compare** | Mirror read/idempotent prod traffic to candidate revision and diff status, latency, and payloads. |
| **Feature flags & canary** | Progressive rollout (`1% -> 10% -> 50% -> 100%`) with fail-closed kill-switch and automated rollback SLOs. |
| **Tracing & structured logs** | OpenTelemetry `traceparent` propagation; PII-redacted JSON logs with `trace_id` and `release`. |
| **RUM & profiling** | Web Vitals (web), startup/crash-free/FPS (mobile), continuous CPU/memory profiling (services). |
| **Chaos & auditing** | Explicit timeouts, retries with jitter, circuit breakers, fault injection; immutable audit trail for sensitive mutations. |
| **On-call readiness** | Symptom-based SLO burn-rate alerts + concise rollback runbook executable in < 5 minutes. |

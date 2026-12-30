# Safety Net Coverage Matrix (Pre-Production → Post-Release)

Mapping of engineering safety-net practices (Lauren Tan / Cindy Sridharan) to concrete
skills and stack-specific tooling.

## 1. Pre-Production (`preprod-rigor` + `security-threat-gate`)

| Practice | TS / React (Web) | React Native | Node.js | Python | IaC / CI |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Static Analysis & Lint** | `tsc --noEmit`, ESLint | `tsc --noEmit`, ESLint | `tsc --noEmit`, ESLint | `ruff`, `mypy`/`pyright` | `tflint`, `actionlint`, `yamllint` |
| **Property-Based Tests** | `fast-check` | `fast-check` | `fast-check` | `hypothesis` | Policy-as-code invariants |
| **Fuzz Tests** | `fast-check` / Jazzer.js | `fast-check` | Jazzer.js | `atheris` / `hypothesis` | Malformed input vars |
| **Mutation Tests** | StrykerJS | StrykerJS | StrykerJS | `mutmut` | — |
| **Contract Tests** | Zod / OpenAPI / Pact | Zod / OpenAPI / Pact | Zod / OpenAPI / Pact | Pydantic / Schemathesis | Output/state schema checks |
| **Formal Verification** | XState / branded types | XState / branded types | XState / TLA+ (critical) | TLA+ / CrossHair | OPA / Conftest |
| **Benchmark & Perf** | `vitest bench`, Lighthouse | Reassure / FlashList perf | `mitata` / `tinybench` | `pytest-benchmark` | Plan/apply timing |
| **UI/UX & Usability** | Playwright + `axe-core` | Maestro / Detox + a11y | — | — | — |
| **Threat Modeling & Pen** | STRIDE, Semgrep, XSS/CSP | STRIDE, deep-link/storage | STRIDE, Semgrep, OWASP | STRIDE, Bandit/Semgrep | Checkov, Trivy, IAM least-priv |

## 2. Testing in Production — Deploy (`prod-deploy-release`)

| Practice | Implementation Pattern |
| :--- | :--- |
| **Config Tests** | Validate env vars & secrets at boot with Zod (TS/Node) or Pydantic `BaseSettings` (Python); `terraform plan` / `pulumi preview` in CI. |
| **Load & Soak Tests** | `k6` or `locust` scripts targeting staging/canary endpoints; soak tests for memory leaks in Node.js/Python workers. |
| **Shadowing / Tap Compare** | Mirror read/idempotent production traffic to the new version (NGINX/Envoy/ALB/Lambda) and diff responses without affecting users. |

## 3. Testing in Production — Release (`prod-deploy-release`)

| Practice | Implementation Pattern |
| :--- | :--- |
| **Feature Flagging** | Wrap new UI flows, RN screens, and API behaviors behind flags (LaunchDarkly, Unleash, Flagsmith, or config-driven flags). |
| **Canarying & Traffic Shaping** | Progressive rollout (1% → 10% → 50% → 100%); for React Native, staged EAS Update / store rollout with version gates. |
| **Exception Tracking** | Sentry (or equivalent) with uploaded source maps (React/RN/Node) and release/commit tags. |

## 4. Testing in Production — Post-Release (`post-release-observability`)

| Practice | Implementation Pattern |
| :--- | :--- |
| **Tracing & Logs/Events** | OpenTelemetry trace propagation (`traceparent`) from React/RN → Node/Python; structured JSON logs without PII. |
| **RUM & Profiling** | Core Web Vitals (React), startup/FPS/ANR (RN), `clinic.js`/`0x` (Node), `py-spy`/`cProfile` (Python). |
| **A/B Tests & Teeing** | Guardrail metrics on experiments; traffic teeing for offline replay. |
| **Chaos Testing** | Fault injection (latency, 5xx, dependency down) to verify timeouts, retries, and circuit breakers. |
| **Auditing & On-Call** | Immutable audit events for auth/billing/data mutations; SLO alerts + actionable runbook. |

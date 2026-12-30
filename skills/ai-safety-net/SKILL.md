---
name: ai-safety-net
description: >-
  Orchestrates a risk-based verification and safety-net workflow for AI-generated code
  to minimize human cognitive load without sacrificing reliability. Use this skill
  whenever implementing non-trivial features, refactoring critical paths, modifying
  auth/payments/infra, or when the user asks to verify, harden, or ship AI-written code
  across TypeScript/React, React Native, Node.js, Python, IaC, or CI/CD.
---

# AI Safety Net (Guide Skill)

AI can generate code faster than humans can review it line-by-line. This skill shifts
human effort from **reading every line** to **reviewing deterministic evidence** across
Pre-Production, Deploy, Release, and Post-Release gates.

> Skip basic unit/integration test instructions here—focus on the **high-leverage gates**
> that catch AI blind spots (happy-path bias, weak tests, missing rollback/telemetry).

## Step 1: Classify the Change (Risk & Domain)

Before writing or signing off on code, classify the change:

| Risk Tier | Triggers | Required Safety Net |
| :--- | :--- | :--- |
| **Low** | Copy, styling, isolated UI tweak, docs | Static analysis/lint + existing test suite |
| **Medium** | New component, non-critical endpoint, state change | `preprod-rigor` (contracts + property/UI checks) |
| **High** | Core business logic, parsers, auth, payments, DB migrations, mobile OTA | `preprod-rigor` (mutation + property/fuzz) + `security-threat-gate` + `prod-deploy-release` (feature flag + canary) |
| **Critical** | IaC, IAM/network, multi-service orchestration, high-throughput paths | All 4 specialist skills, including `post-release-observability` (tracing, chaos/load, on-call runbook) |

## Step 2: Route to Correlated Specialist Skills

Activate only the skills needed for the classified risk and stack:

1. **Pre-Production Rigor** → [preprod-rigor](../preprod-rigor/SKILL.md)
   *Use for:* Mutation testing, property-based & fuzz tests, contract tests, strict static analysis, benchmarks, and UI/accessibility verification.
2. **Security & Threat Gate** → [security-threat-gate](../security-threat-gate/SKILL.md)
   *Use for:* Threat modeling (STRIDE), SAST/DAST, dependency/secret scanning, IaC security, and penetration checks.
3. **Deploy & Release Safety** → [prod-deploy-release](../prod-deploy-release/SKILL.md)
   *Use for:* Config validation, load/soak tests, shadowing/tap-compare, feature flags, canary rollouts, and exception tracking.
4. **Post-Release & Observability** → [post-release-observability](../post-release-observability/SKILL.md)
   *Use for:* OpenTelemetry tracing, structured logs, RUM/profiling, chaos testing, auditing, and on-call runbooks.

For the full mapping of every practice to stack-specific tools, read [references/matrix.md](./references/matrix.md).

## Step 3: Produce a Human Review Brief

Never end a High or Critical task with just "Done, tests pass." Present a concise **Human Review Brief** covering:

1. **Risk Tier & Scope:** What changed and why it maps to Low/Medium/High/Critical.
2. **Evidence Collected:** Exact commands run and outcomes (e.g., mutation score, property tests, contract checks, security scan, IaC plan).
3. **Production Guardrails:** Feature flag name, rollback/kill-switch mechanism, and telemetry/alerts added.
4. **Human Attention Needed:** Only the 1–3 assumptions, trade-offs, or threat-model decisions that actually require human judgment.

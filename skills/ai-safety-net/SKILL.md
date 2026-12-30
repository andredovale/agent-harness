---
name: ai-safety-net
description: >-
  Risk-based verification guide for AI-generated code across any language or
  platform. Minimizes human cognitive load by replacing line-by-line review with
  deterministic evidence across Pre-Production, Deploy, Release, and Post-Release gates.
---

# AI Safety Net

Shift human effort from reading every line to reviewing **deterministic evidence**.
Skip basic unit-test advice—focus on high-leverage gates that catch AI blind spots.

## 1. Classify Risk

| Tier | Triggers | Required Gates |
| :--- | :--- | :--- |
| **Low** | Copy, styling, isolated UI tweak, docs | Static analysis/lint + existing suite |
| **Medium** | New component, non-critical endpoint, state change | `preprod-rigor` (contracts + property/UI checks) |
| **High** | Core logic, parsers, auth, billing, DB migrations, mobile OTA | `preprod-rigor` + `security-threat-gate` + `prod-deploy-release` |
| **Critical** | IaC, IAM/network, distributed coordination, hot paths | All 4 skills, including `post-release-observability` |

## 2. Route to Specialist Skills

- [preprod-rigor](../preprod-rigor/SKILL.md) — mutation, property/fuzz, contract, static, formal, benchmark, and UI/a11y gates.
- [security-threat-gate](../security-threat-gate/SKILL.md) — threat modeling, SAST/DAST, secrets/deps, IaC security, negative tests.
- [prod-deploy-release](../prod-deploy-release/SKILL.md) — config validation, DB migrations, load/soak, shadowing, feature flags, canary, exception tracking.
- [post-release-observability](../post-release-observability/SKILL.md) — tracing, structured logs, RUM/profiling, A/B guardrails, chaos, auditing, on-call runbooks.

Tool mappings by language/stack live in [references/matrix.md](./references/matrix.md).

## 3. Human Review Brief

For High/Critical changes, close with a brief containing only:
1. **Risk tier & scope:** Why this tier applies.
2. **Evidence:** Commands run and key results (mutation score, property/fuzz, contracts, security scan, migration/IaC plan).
3. **Production guardrails:** Feature flag, rollback/kill-switch, and alerts/telemetry added.
4. **Human decisions needed:** The 1–3 assumptions, trade-offs, or irreversible choices that require judgment.

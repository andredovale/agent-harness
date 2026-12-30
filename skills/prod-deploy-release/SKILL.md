---
name: prod-deploy-release
description: >-
  Guides safe Deploy and Release practices ("Testing in Production" stages 1 & 2)
  for AI-generated changes: config validation, load and soak tests, shadowing /
  tap compare, feature flagging, canarying, traffic shaping, and exception tracking
  across React, React Native, Node.js, Python, and IaC.
---

# Production Deploy & Release Safety

Passing pre-production tests does not guarantee safety under real traffic, real configs,
or real devices. Decouple **deploy** (artifacts in prod) from **release** (users exposed).

## Phase A: Deploy Gates (Before Exposing Traffic)

1. **Config Tests (Fail Fast at Boot):**
   * Validate all environment variables and config schemas at startup (Zod in TS/Node; Pydantic `BaseSettings` in Python).
   * For IaC, run `plan`/`preview` and fail on unexpected destructive diffs (e.g., DB replacement).
2. **Load & Soak Tests:**
   * For new or modified hot endpoints/workers, run a `k6` or `locust` load test against staging/canary.
   * For long-running Node.js/Python services, run a soak test (sustained load over time) to catch memory leaks, connection-pool exhaustion, or event-loop blocking.
3. **Shadowing & Tap Compare:**
   * When refactoring critical read/idempotent APIs (Node.js/Python), mirror production traffic to the new candidate (shadow deploy) and diff status codes, latency, and payloads (**tap compare**) before switching live traffic.

## Phase B: Release Gates (Progressive Exposure)

1. **Feature Flagging (Mandatory for High-Risk Changes):**
   * Wrap new React UI flows, React Native screens, and API paths behind a feature flag with a fast **kill-switch**.
   * Ensure safe defaults when the flag provider is unreachable (fail closed for risky features).
   * **React Native:** Combine feature flags with staged OTA updates (e.g., EAS Update channels/rollout %) and runtime version compatibility checks.
2. **Canarying & Traffic Shaping:**
   * Roll out progressively: `1% → 10% → 50% → 100%` (or internal dogfooding cohort first).
   * Define explicit **automated rollback triggers** (e.g., 5xx rate > 1%, p95 latency > 2x baseline, crash-free sessions < 99.5%).
3. **Exception Tracking:**
   * Verify Sentry (or equivalent) captures unhandled exceptions and promise rejections with **source maps** uploaded (React/RN/Node) and `release` + `environment` tags set.

## Portable CI Template

Use [examples/ci-deploy-release.yml](./examples/ci-deploy-release.yml) as a portable YAML reference for CI/CD.

## Validation

Confirm config validation passes on a dry-run boot, feature flag & rollback path are documented, and exception tracking/source-map upload is verified.

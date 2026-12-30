---
name: post-release-observability
description: >-
  Ensures post-release observability and resilience ("Testing in Production" stage 3):
  distributed tracing, structured logs/events, Real User Monitoring (RUM), profiling,
  A/B guardrails, traffic teeing, chaos testing, auditing, and on-call runbooks
  across React, React Native, Node.js, Python, and IaC.
---

# Post-Release Observability & Resilience

Shipping AI-generated code without observability forces humans to debug blind in
production. Every Critical or customer-facing change must ship with telemetry,
resilience checks, and an on-call-ready runbook.

## 1. Distributed Tracing & Structured Logs/Events

* **Tracing (OpenTelemetry):** Propagate `traceparent` from React / React Native requests through Node.js / Python APIs, background jobs, and DB queries.
* **Structured Logs/Events:** Emit JSON logs with `trace_id`, `request_id`, `user_id` (hashed/opaque), `release`, and `duration_ms`. Never log tokens, passwords, or raw PII.
* **Business Events:** Instrument key funnel/state transitions (e.g., `checkout.started`, `payment.failed`) so silent logic bugs show up as metric drops.

## 2. Real User Monitoring (RUM) & Profiling

* **React (Web):** Track Core Web Vitals (LCP, INP, CLS), JS error rate, and API latency by route.
* **React Native:** Track app startup time, JS/UI frame drops, ANR/crashes, and offline/retry behavior.
* **Node.js / Python:** Ensure continuous or on-demand profiling readiness (`clinic.js`/`0x` for Node; `py-spy` for Python) on CPU/memory-heavy workers.

## 3. A/B Tests, Dynamic Exploration & Teeing

* **A/B Tests:** Never ship an experiment without **guardrail metrics** (latency, error rate, crash rate) that auto-halt the variant if degraded.
* **Traffic Teeing / Dynamic Exploration:** For complex migrations, tee live read traffic to an offline/staging sink for replay validation against edge-case real inputs.

## 4. Chaos Testing & Resilience

On critical integrations (DB, cache, third-party APIs):
* Verify explicit **timeouts**, **bounded retries with jitter**, and **circuit breakers / fallbacks**.
* Periodically inject faults (latency spikes, 503s, packet loss) in staging or controlled prod blasts to confirm graceful degradation.

## 5. Auditing & On-Call Experience

* **Auditing:** Record immutable audit logs (`who`, `what`, `when`, `before/after` or `reason`) for auth, permissions, billing, and destructive actions.
* **On-Call Experience:** Every new service or critical flow must include:
  1. **SLOs & Alerts:** Symptom-based alerts (error rate / latency burn-rate), not noisy CPU spikes.
  2. **Concise Runbook:** How to verify health, toggle the feature flag/kill-switch, and roll back in < 5 minutes.

## Portable Observability Template

Use [examples/observability-checklist.yml](./examples/observability-checklist.yml) as a portable YAML spec for SLOs, alerts, and telemetry requirements.

## Validation

Confirm trace propagation, structured logging (no PII), SLO alert definitions, and the rollback runbook are present in the repository or IaC config.

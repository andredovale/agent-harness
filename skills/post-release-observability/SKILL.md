---
name: post-release-observability
description: >-
  Ensures post-release observability and resilience across any language or platform:
  distributed tracing, structured logs/events, RUM/profiling, A/B guardrails,
  traffic teeing, chaos testing, auditing, and on-call runbooks.
---

# Post-Release Observability & Resilience

Every Critical or customer-facing change must ship with telemetry, graceful
degradation, and an actionable rollback path—never debug blind in production.

## Gates

1. **Tracing & structured logs/events:** Propagate trace context (`traceparent`) across clients, APIs, jobs, and data stores. Emit PII-redacted structured JSON logs with `trace_id`, `release`, and `duration_ms`. Instrument key business state transitions.
2. **RUM & profiling:** Track real-user latency/errors/vitals on web, startup/crash-free/frame metrics on mobile, and CPU/memory profiling readiness on backend services.
3. **A/B guardrails & teeing:** Experiments must define automated guardrail metrics that halt degraded variants. Use traffic teeing to replay real edge-case inputs offline during complex migrations.
4. **Resilience & chaos testing:** Enforce explicit timeouts, bounded retries with jitter, and circuit breakers/fallbacks on external dependencies. Periodically inject faults (latency, errors, dependency outage) in staging or controlled blasts.
5. **Auditing:** Record immutable audit events (`actor`, `action`, `target`, `timestamp`) for auth, permission, billing, and destructive mutations.
6. **On-call experience:** Define symptom-based SLO burn-rate alerts (not noisy CPU thresholds) and a concise runbook to disable the flag or roll back in < 5 minutes.

## Portable Spec Template

Adapt [examples/observability-checklist.yml](./examples/observability-checklist.yml) to your observability stack.

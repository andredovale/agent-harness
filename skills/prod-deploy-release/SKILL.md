---
name: prod-deploy-release
description: >-
  Enforces safe Deploy and Release practices across any language or platform:
  config validation, backward-compatible database migrations, load/soak tests,
  shadowing/tap compare, feature flagging, canary rollouts, and exception tracking.
---

# Production Deploy & Release Safety

Decouple **deploy** (artifact in prod) from **release** (users exposed).

## Deploy Gates (Before Exposing Traffic)

1. **Config tests:** Schema-validate all required env vars/config at startup (fail fast). Dry-run/plan IaC and block unexpected destructive diffs.
2. **Database & data migrations:** Use **expand-and-contract** for schema changes (additive change → deploy compatible code → backfill → switch reads/writes → drop old column/table later). Never mix destructive drops with code that still needs them; verify rollback safety.
3. **Load & soak tests:** Run load tests on modified hot paths and sustained soak tests on long-running services/workers to catch memory or connection-pool leaks.
4. **Shadowing & tap compare:** For critical read/idempotent refactors, mirror live traffic to the candidate revision and diff status codes, latency, and payloads before switching traffic.

## Release Gates (Progressive Exposure)

1. **Feature flagging:** Wrap risky UI, mobile, and API behaviors behind a kill-switch that fails closed if the flag service is unreachable. On mobile, pair flags with staged store/OTA rollouts and runtime-version gates.
2. **Canarying & traffic shaping:** Roll out progressively (`1% -> 10% -> 50% -> 100%`) with explicit automated rollback triggers (e.g., error rate, p95 latency, crash-free rate).
3. **Exception tracking:** Confirm unhandled errors are captured with source maps/debug symbols, `release`, and `environment` tags.

## Portable CI Template

Adapt [examples/ci-deploy-release.yml](./examples/ci-deploy-release.yml) to your CI/CD provider.

---
name: security-threat-gate
description: >-
  Performs lightweight threat modeling, SAST/DAST, dependency and secret scanning,
  IaC security validation, and negative security tests on AI-generated code across
  any language or platform.
---

# Security & Threat Gate

AI models optimize for making features work and often overlook trust boundaries.
Use this gate when touching auth, permissions, payments, webhooks, file uploads,
external APIs, mobile deep links, data storage, or IaC/IAM.

## Gates

1. **STRIDE threat check (trust boundaries):**
   - **Auth / Spoofing:** Verify identity/tokens server-side on every protected operation; never trust client claims.
   - **Tampering / Injection:** Validate inputs at boundaries, parameterize queries, sanitize untrusted output/HTML.
   - **Information disclosure:** Strip secrets, stack traces, and PII from responses, bundles, and logs.
   - **Privilege escalation (IDOR/BOLA):** Enforce resource ownership and tenant scope, not just authentication.
   - **SSRF & webhooks:** Allowlist/validate outbound URLs against private ranges; verify webhook signatures in constant time.
2. **Automated scanning:** Run secret detection, SAST, dependency vulnerability audits, and IaC/container policy checks (see [matrix.md](../ai-safety-net/references/matrix.md)).
3. **Negative security tests:** For every new or modified boundary/endpoint, add at least one failing-case test (missing auth, wrong tenant/owner, malformed input, oversized payload).
4. **Least-privilege defaults:** No wildcard IAM policies, no public storage/ingress unless required, encrypted secrets/storage on client and server.

## Portable CI Template

Adapt [examples/ci-security-gate.yml](./examples/ci-security-gate.yml) to your CI/CD provider.

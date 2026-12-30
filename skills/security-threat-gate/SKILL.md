---
name: security-threat-gate
description: >-
  Performs structured threat modeling, SAST/DAST, dependency and secret scanning,
  IaC security validation, and focused penetration checks on AI-generated code.
  Use when touching authentication, authorization, payments, webhooks, file uploads,
  external APIs, mobile deep links, or infrastructure/IAM definitions.
---

# Security & Threat Gate

AI models optimize for "making it work," often introducing subtle trust-boundary flaws
(IDOR, SSRF, overly broad IAM, unvalidated redirects, insecure mobile storage).

## 1. Lightweight Threat Modeling (STRIDE Check)

Before signing off on High/Critical changes, map the **trust boundaries** and answer:
* **Spoofing & Broken Auth:** Are tokens/sessions verified server-side on every protected route? (Never trust client claims in React/RN).
* **Tampering & Injection:** Are all inputs validated at the boundary (Zod/Pydantic), parameterized in SQL/ORM, and sanitized before HTML/eval?
* **Information Disclosure:** Are secrets, stack traces, and PII stripped from API responses, client bundles, and logs?
* **Elevation of Privilege (IDOR/BOLA):** Does every resource read/write verify ownership/tenant scope, not just "user is logged in"?
* **SSRF & Webhooks:** Are outbound URLs allowlisted/validated against private IP ranges? Are incoming webhook signatures verified with constant-time comparison?

## 2. Stack-Specific Security Checks

* **Frontend (TypeScript / React):**
  * No `dangerouslySetInnerHTML` without DOMPurify; enforce strict CSP headers.
  * Never embed private API keys in `VITE_*` / `NEXT_PUBLIC_*` env vars.
* **Mobile (React Native):**
  * Store tokens in `expo-secure-store` / Keychain / Keystore—never `AsyncStorage`.
  * Validate universal/deep link parameters as untrusted external input.
  * Disable cleartext HTTP in production builds; verify SSL/TLS pinning where required.
* **Backend (Node.js / Python):**
  * Enforce rate limiting on auth, OTP, and expensive endpoints.
  * Check `npm audit --audit-level=high` / `pip-audit` and run `semgrep` rulesets.
* **Infrastructure as Code (IaC):**
  * Enforce least-privilege IAM (no `Action: "*"` on `Resource: "*"`).
  * Block public storage buckets, unrestricted `0.0.0.0/0` ingress, and unencrypted volumes using `checkov` or `trivy config`.

## 3. Focused Penetration & Secret Scanning

* Run secret detection (`gitleaks` or `trufflehog`) across staged changes and git history.
* For new/modified API endpoints, write at least one **negative security test** per endpoint (missing auth, wrong tenant ID, malformed payload, oversized body).

## Portable CI Template

Use [examples/ci-security-gate.yml](./examples/ci-security-gate.yml) as a portable YAML reference for CI/CD.

## Validation

Confirm zero high/critical SAST, secret, dependency, and IaC policy findings, and report any accepted risks explicitly in the Human Review Brief.

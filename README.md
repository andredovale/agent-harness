# Personal AI Harness

Canonical home for global agent instructions (`AGENTS.md`) and shared skills (`skills/`), linked into `~/.agents/skills/` and any instruction target via `install.sh`.

## Layout

| Path | Purpose |
| --- | --- |
| `AGENTS.md` | Concise global engineering contract |
| `routes.local.md` | Personal project routing (gitignored) |
| `skills/ai-safety-net/` | Risk-based verification guide and Human Review Brief orchestrator |
| `skills/preprod-rigor/` | Mutation, property/fuzz, contract, static, benchmark, and UI/a11y gates |
| `skills/security-threat-gate/` | STRIDE threat modeling, SAST/DAST, secret/dependency, and IaC security checks |
| `skills/prod-deploy-release/` | Config validation, load/soak, shadowing, feature flags, canary, and exception tracking |
| `skills/post-release-observability/` | Tracing, structured logs, RUM/profiling, A/B guardrails, chaos, auditing, and runbooks |
| `skills/reviewing-prs/` | Independent review of another person's GitHub PR |
| `skills/pr-address-comments/` | Triage and address review feedback on your own PR |
| `skills/protector-workflow/` | Personal context and traps for `web-react-protector-user-client` |
| `skills/grill-me/` | Relentless design interview |
| `scripts/install.py` | Links `skills/*` and optional `AGENTS.md` targets |

## Install

```sh
bash install.sh
# Optionally also link AGENTS.md to one or more global instruction paths:
bash install.sh --instructions-target ~/.agents/AGENTS.md
```

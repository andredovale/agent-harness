# Personal AI Harness

Canonical home for global agent instructions (`AGENTS.md`) and shared skills (`skills/`), copied into `~/.agents/skills/` and any instruction target via `install.sh` or `scripts/install.py` (no symlinks required).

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
| `skills/grill-me/` | Relentless design interview |
| `scripts/install.py` | Cross-platform copy installer for `skills/*` and optional `AGENTS.md` targets |

## Install

```sh
# Preview without writing:
python3 scripts/install.py --dry-run

# Copy skills to ~/.agents/skills/:
bash install.sh

# Optionally also copy AGENTS.md to one or more global instruction paths:
bash install.sh --instructions-target ~/.agents/AGENTS.md

# Overwrite existing destinations:
python3 scripts/install.py --force
```

## Disclaimer

Built iteratively since November 2025 based on personal experience, references from specialists in the field, and ongoing refinement with AI agents.


# Agent Harness

Minimal, harness-agnostic global contract (`AGENTS.md`) and shared safety-net skills (`skills/`) for AI-assisted software engineering in any language or platform. No symlinks required.

## Layout

| Path | Purpose |
| --- | --- |
| `AGENTS.md` | Lean global contract (precedence, autonomy boundary, approval gates) |
| `skills/ai-safety-net/` | Risk-tier verification guide, stack matrix, and Human Review Brief |
| `skills/preprod-rigor/` | Static, property/fuzz, mutation, contract, formal, benchmark, and UI/a11y gates |
| `skills/security-threat-gate/` | STRIDE threat modeling, SAST/DAST, secrets/deps, IaC, and negative tests |
| `skills/prod-deploy-release/` | Config tests, expand-and-contract DB migrations, load/soak, shadowing, flags, canary |
| `skills/post-release-observability/` | Tracing, structured logs, RUM/profiling, A/B guardrails, chaos, auditing, runbooks |
| `skills/reviewing-prs/` | Independent review of another author's GitHub PR (requires `gh` CLI) |
| `skills/pr-address-comments/` | Triage and address review feedback on your own GitHub PR (requires `gh` CLI) |
| `skills/grill-me/` | Relentless design interview |
| `scripts/install.py` | Cross-platform copy installer (`--dry-run`, `--force`) |
| `scripts/validate.py` | Validates skill frontmatter, relative links, and installer dry-run |

## Install & Validate

```sh
python3 scripts/validate.py
python3 scripts/install.py --dry-run
bash install.sh                                         # copies skills to ~/.agents/skills/
bash install.sh --force                                 # updates existing destinations
bash install.sh --instructions-target ~/.agents/AGENTS.md
```

## Disclaimer

Built iteratively since November 2025 based on personal experience, references from specialists in the field, and ongoing refinement with AI agents.

These instructions and skills are **soft guardrails**. To safely approach high autonomy, pair them with deterministic **hard gates** in your target projects (required CI checks, branch protection, hooks, sandboxing, and automated rollback).

## License

[MIT](./LICENSE)

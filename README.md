# Personal AI Harness

Canonical home for global agent instructions (`AGENTS.md`) and shared skills (`skills/`), linked into `~/.agents/skills/` and tool config directories via `install.sh`.

## Layout

| Path | Purpose |
| --- | --- |
| `AGENTS.md` | Concise global engineering contract |
| `routes.local.md` | Personal project routing (gitignored) |
| `skills/reviewing-prs/` | Independent review of another person's GitHub PR |
| `skills/pr-address-comments/` | Triage and address review feedback on your own PR |
| `skills/protector-workflow/` | Personal context and traps for `web-react-protector-user-client` |
| `skills/grill-me/` | Relentless design interview |
| `scripts/install.py` | Symlinks `AGENTS.md` and `skills/*` into supported tools |

## Install

```sh
bash ~/.agents/harness/install.sh --tool opencode   # or: codex, copilot, all
```

`personal.md` is a symlink to `AGENTS.md` for legacy tool compatibility.

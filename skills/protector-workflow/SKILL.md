---
name: protector-workflow
description: Personal project context and durable gotchas for web-react-protector-user-client (Protector Web). Load alongside repo AGENTS.md before coding, testing, debugging, or delivering changes in this repo.
---

# Protector Web (personal context)

Repository `AGENTS.md` and `.agents/skills/*` own team conventions, architecture, styling, testing, and workflows. This skill only adds personal durable gotchas and integration details not covered in repo docs.

## Verification traps

- **Full `apps/web` Vitest suite is slow/flaky locally:** Run targeted files locally; rely on CircleCI for the full suite.
- **Avoid `CI=1` locally:** It can break the Nx graph when E2E credentials are missing.
- **Module-boundary cycles can pass builds/tests:** Run `npx nx lint web` and lint affected libs whenever imports or boundaries change.
- **Positional test paths:** Pass positional paths (not Jest flags), e.g. `npx nx test web requests.test`, `npx nx test entities regional-overview`, `npx nx e2e web-e2e apps/web-e2e/src/tests/<feature>/<feature>.spec.ts --reporter=list`. Confirm output ran only the intended cases.
- **Typecheck check:** Verify `nx typecheck web` actually checks application files (it has historically aborted early on config issues). If broken, inspect the real error before trying any workaround.

## Browser & E2E

- Read `apps/web-e2e/CONVENTIONS.md` and `COVERAGE.md` before changing specs.
- Reuse existing auth state; login/2FA is a pair task with the user.
- Prefer stable test IDs; avoid translated text, `.ant-*` selectors, or timed sleeps. MFE-owned routes are navigation-only.
- Mutating specs require `@mutating`, `retries: 0`, cleanup, and explicit approval for the target environment (they can hit a shared backend).

## Product & integrations

- **Ownership:** Protector is primarily analytics; many admin/CRUD screens live in sibling products. Check ownership before expanding scope.
- **Translations:** Phrase owns translations; generated locale JSON is ignored. Use `t('key.path')` without `defaultValue`.
- **Dayjs:** Plugins are initialized centrally; do not add per-file plugin setup.
- **Observability / CI:** Datadog RUM (not Sentry), CircleCI, SonarQube key `syngenta-digital_web-react-protector-user-client`.
- **Jira (read-only):** Use the authenticated MCP connector. P40 ticket narratives often live in custom fields:
  - Problem: `customfield_10203`
  - Functionality: `customfield_10200`
  - Flow: `customfield_10201`
  - Expected Behaviour: `customfield_10202`
  - Affected Feature: `customfield_10273`
  - Team: `customfield_10300`
- **Credentials:** Never use account credentials from tickets against real client data; let the user drive auth.
- **Attribution:** Repo policy currently discourages coauthor trailers; follow repo policy over personal preference.

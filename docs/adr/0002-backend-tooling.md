# 0002. Backend tooling and versions

**Status:** Accepted
**Date:** 2026-12-19

## Context

The backend skeleton (#3, PR #4) had to choose versions and tools that ADR 0001 and the roadmap left open: the Django release line, the dependency manager, the linter, the test runner, how settings and database connections are read, and the Postgres version. Each was made in that PR; this ADR records them in one place so they aren't rediscovered from the code.

## Decisions and options considered

| Area | Decision | Alternatives | Why |
|---|---|---|---|
| Django | **5.2 LTS** (capped `<5.3`) | 6.x | 5.2 has security support until April 2028. 6.x releases are short-lived until the next LTS (6.2, scheduled for 2027); move to that LTS in one planned step. |
| Python | **3.12** | 3.13, 3.14 | Matches the roadmap; widest support across ML/speech libraries needed in Phase 2. |
| Dependencies | **uv** (`pyproject.toml` + `uv.lock`, dependency groups for dev tools) | pip + requirements files, Poetry | One fast tool that installs Python itself, locks exactly, and is used the same way in CI, Docker and on laptops. |
| Lint and format | **ruff** (lint + format) | flake8 + black + isort | One tool, one config, fast enough to run on every save. Rules include bandit (`S`) and Django (`DJ`) checks. |
| Tests | **pytest + pytest-django** | Django's unittest runner | Plain `assert`s, fixtures, parametrisation; runs Django's test database setup. |
| Settings | **django-environ**, every deployment value from the environment | `os.environ` by hand, python-decouple | Typed parsing (bool, list, int) and `.env` loading in one small library. Secrets have no defaults. |
| Database config | **Separate `POSTGRES_*` variables**, not a `DATABASE_URL` | `DATABASE_URL` | No URL-encoding rules for passwords, and Docker Compose can pass each variable through without writing credentials in the compose file (PR #4 review). |
| Postgres driver | **psycopg 3** (binary wheels) | psycopg2 | Maintained successor, supported by Django since 4.2, and has async support for the Channels work in Phase 2. |
| Postgres | **17** | 18, 16 | Mature major, supported until November 2029; the same image in compose and CI. 18 (September 2025) changes the official image's data directory layout (`PGDATA` under `/var/lib/postgresql/18/docker`, volume mounted at `/var/lib/postgresql`), so it's one planned upgrade with its own PR, done before real data exists (#9). |

## Consequences

- Upgrading Django past 5.2 is a deliberate change with its own PR, not a Dependabot bump (the `<5.3` cap keeps Dependabot to patch releases).
- Contributors need uv locally for tests and linting; Docker-only use needs nothing but Docker.
- CI and the Dockerfile must keep using `uv sync --locked`, so a stale `uv.lock` fails rather than silently resolving new versions.
- Postgres 17 → 18 is scheduled before the first real deployment (#9), while it's still only a config change and a reset of dev volumes.
- A hosting provider that only offers `DATABASE_URL` needs a small adapter in settings; add it when a real deployment needs it (#7).

# Dhvani

**Dhvani Front Desk** is an open-source AI receptionist for small businesses: a
website widget that answers callers from a business's own documents, books
appointments, and takes messages — in English and Hindi, with no phone line required
to start.

Start here:

- [`docs/whitepaper.md`](docs/whitepaper.md) — the idea, the problem, and why it's
  built this way.
- [`docs/roadmap.md`](docs/roadmap.md) — the phased build plan and how to contribute.

## Status

Phase 0 (foundation) in progress. The backend API skeleton is in place: Django + Django
REST Framework, Postgres, Docker Compose and CI, with a health endpoint. The frontend,
the knowledge base and the agent itself come next. Work is tracked as GitHub issues under
[jus-a-dev/dhvani](https://github.com/jus-a-dev/dhvani), grouped by phase, with
`good first issue` and `help wanted` labels for newcomers.

## Quick start

You need Docker Engine 25+ with Compose 2.20+ (`docker version`, `docker compose version`) and Python 3.

```sh
cp .env.example .env
# Fill in SECRET_KEY and POSTGRES_PASSWORD in .env. Generate each with:
python3 -c "import secrets; print(secrets.token_urlsafe(50))"

docker compose up -d --build --wait
curl http://127.0.0.1:8000/api/v1/health/
# {"status":"ok","database":"ok"}
```

Postgres is published on `127.0.0.1:5433` so it doesn't clash with a local Postgres.
Set `POSTGRES_PASSWORD` once: to change it later you have to reset the database
(`docker compose down -v`). On Linux, also set `APP_UID` in `.env` to your `id -u`.

To run the tests and linters without Docker for the API, see the commands in
[`CLAUDE.md`](CLAUDE.md#commands) (they use [uv](https://docs.astral.sh/uv/)).

## Licence

MIT — see [`LICENSE`](LICENSE).

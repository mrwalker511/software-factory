# Software Factory Template

A starting point for Python projects built from specs by people and AI agents. One command,
`just check`, decides whether work is done, both locally and in CI.

## Quick start

Install [uv](https://docs.astral.sh/uv/) and [just](https://just.systems/), then run:

```bash
just setup
cp .env.example .env   # optional: the defaults work without it
just dev
just check
```

Run `just` to list every command.

## Start a new project

1. Change `name` and `description` in `pyproject.toml`, then run `uv lock`.
2. Change the default `name` in `src/app/config.py`, `APP_NAME` in `.env.example`, and the
   expected names in `tests/test_smoke.py`.
3. Copy `docs/specs/000-spec-template.md` and write your first spec.

The import package stays `app`, so no imports need to change.

## How work flows

Spec in `docs/specs/`, then tests, then code, then `just check`. See [AGENTS.md](AGENTS.md) for the
full rules.

## Docker

```bash
docker build -t factory-template .
docker run --rm --env-file .env factory-template
```

`--env-file` is optional.

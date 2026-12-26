# Agent Rules

## The gate

**No task is complete until `just check` passes with exit code 0.**

- Run it after your last edit, not before.
- Fix the cause of a failure. Do not delete or skip tests, loosen ruff or pyright settings, or add
  ignore comments just to get a pass. If an ignore is truly needed, scope it to one rule on one line.
- If you cannot get it to pass, say so and show the output. Never report the task as done.

## Workflow

1. **Spec.** For new features or behavior changes, find the approved spec in `docs/specs/`. If there
   is none, draft one from `000-spec-template.md` and get human approval before coding. Typos, small
   fixes, and dependency bumps need no spec.
2. **Test.** Write at least one test for each acceptance criterion.
3. **Build.** Make the smallest change that meets the spec. Respect its non-goals.
4. **Verify.** Run `just fmt`, then `just check`.
5. **Record.** Put lasting architecture choices in `docs/decisions/NNN-short-name.md`: context,
   decision, consequences.

If the spec is unclear or conflicts with the code, stop and ask.

## Layout

| Path | Purpose |
| --- | --- |
| `src/app/config.py` | All settings. The only place that reads environment variables. |
| `src/app/logging.py` | Logging setup. |
| `src/app/main.py` | Entrypoint. Keep it thin and put logic in other modules. |
| `tests/` | Tests, with shared fixtures in `conftest.py`. |
| `docs/specs/` | One spec per feature. |
| `docs/decisions/` | Architecture decision records. |

## Coding standards

- Target Python 3.12+. Type everything; pyright runs in strict mode.
- Import from the package root: `from app.config import Settings`.
- Add new settings to both `Settings` and `.env.example`. Use `SecretStr` for secrets.
- Use `logging.getLogger(__name__)`, not `print()`. Pass data as fields: `extra={"order_id": 1}`.
- Never log or commit secrets, and never commit `.env`.
- Tests must not use the network or depend on a local `.env`.
- Manage dependencies with `uv add` or `uv add --dev`, and commit `uv.lock`. Never edit it by hand.

## Commands

| Command | Purpose |
| --- | --- |
| `just setup` | Install dependencies and git hooks |
| `just dev` | Run the app |
| `just fmt` | Format and auto-fix |
| `just test -k name` | Run selected tests |
| `just check` | Run the full gate |

# Load .env automatically if present
set dotenv-load

# Default: list available commands
default:
    @just --list

# Install dependencies and pre-commit hooks
setup:
    uv sync --all-extras
    uv run pre-commit install

# Run the application locally
dev:
    uv run python -m app.main

# Format code and auto-fix safe lint issues
fmt:
    uv run ruff format .
    uv run ruff check --fix .

# Run read-only lint checks
lint:
    uv run ruff format --check .
    uv run ruff check .

# Run static type checking
typecheck:
    uv run pyright

# Run test suite
test *args:
    uv run pytest {{args}}

# THE GATE: Run all deterministic checks (used by CI and AI agents)
check: lint typecheck test

# Remove build and cache artifacts
clean:
    rm -rf .pytest_cache .ruff_cache .venv dist build

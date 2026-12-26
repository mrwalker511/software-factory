# Stage 1: install locked dependencies and the app into a virtual environment.
FROM python:3.12-slim-bookworm AS builder

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /bin/uv
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never
WORKDIR /app

# Dependencies go first so that code changes do not reinstall them.
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project

COPY src ./src
RUN uv sync --locked --no-dev --no-editable

# Stage 2: copy only the finished environment, without uv or source files.
FROM python:3.12-slim-bookworm

RUN useradd --system --no-create-home app
WORKDIR /app
COPY --from=builder /app/.venv ./.venv
ENV PATH="/app/.venv/bin:$PATH" PYTHONUNBUFFERED=1

USER app
CMD ["python", "-m", "app.main"]

"""Shared pytest fixtures."""

import logging
import os
from collections.abc import Iterator
from pathlib import Path

import pytest


@pytest.fixture(autouse=True)
def isolated_environment(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Hide the developer's `.env` and APP_ variables (`just` exports `.env`)."""
    for key in list(os.environ):
        if key.upper().startswith("APP_"):
            monkeypatch.delenv(key)
    monkeypatch.chdir(tmp_path)


@pytest.fixture(autouse=True)
def restored_root_logger() -> Iterator[None]:
    """Undo `configure_logging` so tests cannot affect each other."""
    root = logging.getLogger()
    handlers, level = root.handlers[:], root.level
    yield
    root.handlers[:] = handlers
    root.setLevel(level)

"""Baseline checks: settings load, logs are structured, and the app runs."""

import json
import logging
import subprocess
import sys
from pathlib import Path

import pytest
from pydantic import ValidationError

from app.config import Settings
from app.logging import configure_logging
from app.main import main


def test_settings_have_working_defaults() -> None:
    settings = Settings()

    assert settings.name == "factory-template"
    assert settings.environment == "development"
    assert settings.log_level == "INFO"


def test_environment_overrides_dotenv(monkeypatch: pytest.MonkeyPatch) -> None:
    Path(".env").write_text("APP_NAME=from-file\nAPP_LOG_LEVEL=DEBUG\n", encoding="utf-8")
    monkeypatch.setenv("APP_NAME", "from-environment")

    settings = Settings()

    assert settings.name == "from-environment"
    assert settings.log_level == "DEBUG"


def test_invalid_setting_is_rejected_without_echoing_it(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_LOG_LEVEL", "not-a-level")

    with pytest.raises(ValidationError) as error:
        Settings()

    assert "log_level" in str(error.value)
    assert "not-a-level" not in str(error.value)


def test_env_example_matches_defaults() -> None:
    example = Path(__file__).parents[1] / ".env.example"
    keys = {
        line.split("=", 1)[0]
        for line in example.read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    }

    assert keys == {f"APP_{name.upper()}" for name in Settings.model_fields}
    assert Settings(_env_file=example) == Settings()  # pyright: ignore[reportCallIssue]


def test_main_logs_startup_as_json(capsys: pytest.CaptureFixture[str]) -> None:
    assert main() == 0

    entry = json.loads(capsys.readouterr().out)
    assert entry["level"] == "INFO"
    assert entry["message"] == "application started"
    assert entry["app"] == "factory-template"
    assert entry["environment"] == "development"


def test_logged_exceptions_stay_on_one_line(capsys: pytest.CaptureFixture[str]) -> None:
    configure_logging("INFO")

    try:
        raise ValueError("boom")
    except ValueError:
        logging.getLogger("test").exception("failed")

    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 1
    assert "ValueError: boom" in json.loads(lines[0])["exception"]


def test_module_entrypoint_exits_cleanly() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "app.main"], capture_output=True, text=True, check=False
    )

    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["logger"] == "app.main"

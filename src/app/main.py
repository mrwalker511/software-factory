"""Application entrypoint. Run with `just dev` or `python -m app.main`."""

import logging
import sys

from app.config import Settings
from app.logging import configure_logging

# Named explicitly because `__name__` is "__main__" under `python -m`.
logger = logging.getLogger("app.main")


def main() -> int:
    """Load settings, set up logging, and return the process exit code."""
    settings = Settings()
    configure_logging(settings.log_level)
    logger.info(
        "application started",
        extra={"app": settings.name, "environment": settings.environment},
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

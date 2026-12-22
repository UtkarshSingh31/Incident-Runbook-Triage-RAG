"""Logging configuration for the application."""

import logging


def configure_logging() -> None:
    """Configure a basic application-wide log format."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

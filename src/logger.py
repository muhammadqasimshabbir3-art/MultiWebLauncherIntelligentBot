"""Logging configuration module."""

import logging
import sys

from src.config import CONFIG


def setup_logger(name: str = "automation_bot", log_level: str = "INFO") -> logging.Logger:
    """Set up and configure logger.

    Args:
        name: Logger name
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)

    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, log_level.upper(), logging.INFO))

    # Avoid adding handlers multiple times
    if logger.handlers:
        return logger

    # Create formatter
    formatter = logging.Formatter(
        fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler (create output directory if it doesn't exist)
    try:
        CONFIG.DIRECTORIES.OUTPUT.mkdir(parents=True, exist_ok=True)
        log_file = CONFIG.DIRECTORIES.OUTPUT / "automation.log"
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    except Exception:
        # If we can't create the log file, just use console handler
        pass

    return logger


# Create default logger instance
logger = setup_logger()

"""
GGCB Logger
Centralized logging configuration for console + file output.
Supports configurable log directory via environment variable GGCB_LOG_DIR.
"""

import logging
import os
from pathlib import Path

# Allow user override via environment variable
custom_dir = os.getenv("GGCB_LOG_DIR")

if custom_dir:
    LOG_DIR = Path(custom_dir).expanduser().resolve()
else:
    # Default: logs directory at the project root
    LOG_DIR = Path(__file__).resolve().parents[3] / "logs"

LOG_DIR.mkdir(parents=True, exist_ok=True)
LOG_FILE = LOG_DIR / "ggcb.log"


def setup_logger(name: str = "ggcb") -> logging.Logger:
    """Create or return a configured logger."""
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger  # already configured

    logger.setLevel(logging.INFO)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))

    # File handler
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    )

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    return logger


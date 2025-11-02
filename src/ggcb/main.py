#!/usr/bin/env python3
"""
GGCB – Genesse Contextual Bio
(c) 2025 Gerard Genesse
"""

import sys
from ggcb.modules.logger import setup_logger


def main():
    logger = setup_logger()
    logger.info("GGCB initialized.")
    logger.info(f"Python version: {sys.version.split()[0]}")
    print("GGCB started — check logs/ggcb.log for details.")


if __name__ == "__main__":
    main()


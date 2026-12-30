import logging
import os
import sys

def setup_logger(name: str = "spark_etl", log_file: str = "pipeline.log", level=logging.INFO) -> logging.Logger:
    """Standard Logger for Spark Pipeline"""
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Preventing duplicate handlers in case of multiple imports
    if logger.handlers:
        return logger
    # Standard format with date log level, and message
    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | [%(name)s:%(funcName)s] - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # 1. Console Handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # 2. File Handler
    os.makedirs("logs", exist_ok=True)
    file_path = os.path.join("logs", log_file)
    file_handler = logging.FileHandler(file_path, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger

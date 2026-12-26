
import logging
from logging.handlers import RotatingFileHandler


def setup_config():
    root_logger = logging.getLogger()

    # Prevent duplicate handler configuration
    if root_logger.handlers:
        return

    root_logger.setLevel(logging.INFO)

    console_handler = logging.StreamHandler()

    file_handler = RotatingFileHandler(
        "agent.log",
        maxBytes=1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)

    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)


def get_logger(name):
    return logging.getLogger(name)

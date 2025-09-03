import os
from rich.logging import RichHandler
from rich.console import Console
from rich.theme import Theme
import logging
import logging.config

# Get root level from environment variable, default to INFO
ROOT_LEVEL = os.environ.get('PROD', "INFO")

# Create a custom theme for different log levels
custom_theme = Theme({
    "info": "bold green",
    "warning": "bold yellow",
    "error": "bold red",
    "debug": "bold blue",
    "critical": "bold white on red"
})

# Create Rich console with our theme
console = Console(theme=custom_theme)

# Configure Rich logging
LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "rich": {
            "format": "%(message)s",
            "datefmt": "[%X]"
        },
    },
    "handlers": {
        "rich": {
            "class": "rich.logging.RichHandler",
            "level": ROOT_LEVEL,
            "formatter": "rich",
            "rich_tracebacks": True,
            "tracebacks_show_locals": True,
            "console": console,
            "show_time": True,
            "show_path": True,
        },
    },
    "loggers": {
        "": {  # root logger
            "level": ROOT_LEVEL,
            "handlers": ["rich"],
            "propagate": False,
        },
        "uvicorn.error": {
            "level": "DEBUG",
            "handlers": ["rich"],
            "propagate": False,
        },
        "uvicorn.access": {
            "level": "DEBUG",
            "handlers": ["rich"],
            "propagate": False,
        },
    },
}

# Apply the configuration
logging.config.dictConfig(LOGGING_CONFIG)

# Create logger for current module
logger = logging.getLogger(__name__)

def log_info(message: str):
    """Log info message with rich formatting"""
    logger.info(message)

def log_error(message: str):
    """Log error message with rich formatting"""
    logger.error(message)

def log_debug(message: str):
    """Log debug message with rich formatting"""
    logger.debug(message)

def log_warning(message: str):
    """Log warning message with rich formatting"""
    logger.warning(message)

def log_critical(message: str):
    """Log critical message with rich formatting"""
    logger.critical(message)
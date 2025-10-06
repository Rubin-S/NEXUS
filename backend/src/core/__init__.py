"""Core module initialization."""

from .config import settings, get_settings
from .exceptions import (
    NexusException,
    GmailAPIException,
    OllamaException,
    AuthenticationException,
    ValidationException,
    NotFoundException,
    RateLimitException,
    nexus_exception_handler
)
from .logging import get_logger, setup_logging

__all__ = [
    # Config
    "settings",
    "get_settings",
    # Exceptions
    "NexusException",
    "GmailAPIException",
    "OllamaException",
    "AuthenticationException",
    "ValidationException",
    "NotFoundException",
    "RateLimitException",
    "nexus_exception_handler",
    # Logging
    "get_logger",
    "setup_logging",
]

"""fastapi-rfc9457 — typed RFC 9457 Problem Details for FastAPI & Pydantic v2."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

from .builtins import (
    BadRequest,
    Conflict,
    Forbidden,
    InternalServerError,
    InvalidParam,
    MethodNotAllowed,
    NotAuthenticated,
    NotFound,
    RetryAfter,
    ServiceUnavailable,
    TooManyRequests,
    UnprocessableContent,
    ValidationProblem,
)
from .client import httpx_raise_hook, parse_problem, raise_for_problem
from .models import PROBLEM_MEDIA_TYPE, ProblemDetail
from .problem import Problem, ProblemError, UndeclaredHeaderWarning
from .wire import wire_model

try:
    __version__ = version("fastapi-rfc9457")
except PackageNotFoundError:  # pragma: no cover
    __version__ = "0.0.0"

__all__ = [
    "PROBLEM_MEDIA_TYPE",
    "BadRequest",
    "Conflict",
    "Forbidden",
    "InternalServerError",
    "InvalidParam",
    "MethodNotAllowed",
    "NotAuthenticated",
    "NotFound",
    "Problem",
    "ProblemDetail",
    "ProblemError",
    "RetryAfter",
    "ServiceUnavailable",
    "TooManyRequests",
    "UndeclaredHeaderWarning",
    "UnprocessableContent",
    "ValidationProblem",
    "__version__",
    "httpx_raise_hook",
    "parse_problem",
    "raise_for_problem",
    "wire_model",
]

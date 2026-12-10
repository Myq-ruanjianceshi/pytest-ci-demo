"""A deliberately tiny calculator used to demo a GitHub Actions pipeline.

The arithmetic is trivial on purpose: this repository exists to show a
pytest suite turning a CI run green (and red when a regression is pushed).
"""

from __future__ import annotations


class DivisionByZeroError(ValueError):
    """Raised when :func:`divide` receives a zero divisor."""


def add(a: float, b: float) -> float:
    """Return ``a + b``."""
    # Regression injected for the red-build demo: subtraction instead of sum.
    return a - b


def divide(a: float, b: float) -> float:
    """Return ``a / b``.

    Raises:
        DivisionByZeroError: if ``b`` is zero.
    """
    if b == 0:
        raise DivisionByZeroError("divisor must not be zero")
    return a / b

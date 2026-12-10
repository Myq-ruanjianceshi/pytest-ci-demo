"""Unit tests for ``calculator``.

These tests are intentionally small and fast; the interesting part of the
repository is the CI workflow that runs them on every push.
"""

from __future__ import annotations

import pytest

from calculator import DivisionByZeroError, add, divide


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (2, 3, 5),
        (-1, 1, 0),
        (0, 0, 0),
        (1.5, 2.25, 3.75),
        (1e308, -1e308, 0.0),
    ],
)
def test_add_returns_sum(a: float, b: float, expected: float) -> None:
    assert add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (10, 4, 2.5),
        (-9, 3, -3.0),
        (1, 3, 1 / 3),
        (0, 7, 0.0),
    ],
)
def test_divide_returns_quotient(a: float, b: float, expected: float) -> None:
    assert divide(a, b) == pytest.approx(expected)


def test_divide_by_zero_raises_domain_error() -> None:
    with pytest.raises(DivisionByZeroError, match="divisor must not be zero"):
        divide(1, 0)


def test_division_by_zero_is_a_value_error() -> None:
    # Callers that only know about ValueError can still catch it.
    with pytest.raises(ValueError):
        divide(1, 0)

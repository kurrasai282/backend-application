
"""Unit tests for calculator operations."""

import pytest

from calculator.operations import (
    add,
    subtract,
    multiply,
    divide,
    power,
)


def test_add():
    """Test addition."""
    try:
        result = add(10, 20)
    except Exception as exc:
        pytest.fail(f"Addition failed: {exc}")
    else:
        assert result == 30
    finally:
        print("Addition test completed.")


def test_subtract():
    """Test subtraction."""
    try:
        result = subtract(30, 10)
    except Exception as exc:
        pytest.fail(f"Subtraction failed: {exc}")
    else:
        assert result == 20
    finally:
        print("Subtraction test completed.")


def test_multiply():
    """Test multiplication."""
    try:
        result = multiply(5, 4)
    except Exception as exc:
        pytest.fail(f"Multiplication failed: {exc}")
    else:
        assert result == 20
    finally:
        print("Multiplication test completed.")


def test_divide():
    """Test division."""
    try:
        result = divide(20, 5)
    except Exception as exc:
        pytest.fail(f"Division failed: {exc}")
    else:
        assert result == 4
    finally:
        print("Division test completed.")


def test_divide_by_zero():
    """Test division by zero raises ZeroDivisionError."""
    try:
        divide(10, 0)
    except ZeroDivisionError as exc:
        assert str(exc) == "Cannot divide by zero"
    else:
        pytest.fail("Expected ZeroDivisionError was not raised.")
    finally:
        print("Division by zero test completed.")


def test_power():
    """Test exponentiation."""
    try:
        result = power(2, 3)
    except Exception as exc:
        pytest.fail(f"Power calculation failed: {exc}")
    else:
        assert result == 8
    finally:
        print("Power test completed.")

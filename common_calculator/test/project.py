"""Calculator operations module.

Provides basic arithmetic operations.
"""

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
    assert add(10, 20) == 30
def test_subtract():
    """Test subtraction."""
    assert subtract(30, 10) == 20
def test_multiply():
    """Test multiplication."""
    assert multiply(5, 4) == 20
def test_divide():
    """Test division."""
    assert divide(20, 5) == 4
def test_divide_by_zero():
    """Test division by zero raises ValueError."""
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)
def test_power():
    """Test exponentiation."""
    assert power(2, 3) == 8


"""Unit tests for selling price calculation."""

import pytest

from calculator.selling_price import calculate_selling_price


def test_normal_discount():
    """Test a 40 percent discount."""
    assert calculate_selling_price(100, 40) == 60


def test_zero_discount():
    """Test zero discount."""
    assert calculate_selling_price(100, 0) == 100


def test_full_discount():
    """Test 100 percent discount."""
    assert calculate_selling_price(100, 100) == 0


def test_negative_price():
    """Test negative price validation."""
    with pytest.raises(ValueError, match="Price cannot be negative"):
        calculate_selling_price(-100, 10)


def test_negative_discount():
    """Test negative discount validation."""
    with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
        calculate_selling_price(100, -10)


def test_discount_above_100():
    """Test discount above 100 percent."""
    with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
        calculate_selling_price(100, 120)


def test_invalid_price():
    """Test invalid price type."""
    with pytest.raises(TypeError, match="Price must be a number"):
        calculate_selling_price("100", 10)


def test_invalid_discount_type():
    """Test invalid discount type."""
    with pytest.raises(TypeError, match="Discount must be a number"):
        calculate_selling_price(100, "20")


def test_boolean_price():
    """Test that boolean values are rejected as prices."""
    with pytest.raises(TypeError):
        calculate_selling_price(True, 10)


def test_boolean_discount():
    """Test that boolean values are rejected as discounts."""
    with pytest.raises(TypeError):
        calculate_selling_price(100, True)

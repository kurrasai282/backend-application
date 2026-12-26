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
    with pytest.raises(ValueError):
        calculate_selling_price(-100, 10)


def test_negative_discount():
    """Test negative discount validation."""
    with pytest.raises(ValueError):
        calculate_selling_price(100, -10)


def test_discount_above_100():
    """Test discount above 100 percent."""
    with pytest.raises(ValueError):
        calculate_selling_price(100, 120)


def test_invalid_price():
    """Test invalid price type."""
    with pytest.raises(TypeError):
        calculate_selling_price("100", 10)

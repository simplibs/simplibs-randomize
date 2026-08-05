import random
from decimal import Decimal
import pytest

# Target
from src.simplibs.randomize.randomizers.stand_alone.primitives.randomize_decimal import (
    randomize_decimal
)


def test_randomize_decimal_default_range():
    """
    Defaultní rozsah je 0.0–1000.0, exponent -2 → výsledek musí být Decimal.
    """
    result = randomize_decimal()
    assert isinstance(result, Decimal)
    assert Decimal("0.00") <= result <= Decimal("1000.00")
    # exponent -2 → dvě desetinná místa
    assert result.as_tuple().exponent == -2


def test_randomize_decimal_min_equals_max():
    """
    Pokud min_value == max_value → výsledek musí být přesně tato hodnota.
    """
    result = randomize_decimal(min_value=10.0, max_value=10.0, exponent=-2)
    assert result == Decimal("10.00")


def test_randomize_decimal_exponent_zero():
    """
    exponent = 0 → výsledek musí být zaokrouhlen na celé číslo.
    """
    result = randomize_decimal(min_value=0.0, max_value=10.0, exponent=0)
    assert isinstance(result, Decimal)
    assert result.as_tuple().exponent == 0  # žádná desetinná místa


def test_randomize_decimal_invalid_min_type():
    """
    min_value musí být numeric → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_decimal(min_value="0.0")


def test_randomize_decimal_invalid_max_type():
    """
    max_value musí být numeric → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_decimal(max_value="100.0")


def test_randomize_decimal_invalid_exponent_type():
    """
    exponent musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_decimal(exponent="2")


def test_randomize_decimal_invalid_range_min_greater_than_max():
    """
    min_value > max_value → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_decimal(min_value=10.0, max_value=5.0)


def test_randomize_decimal_invalid_exponent_positive():
    """
    exponent > 0 → validační chyba (musí být <= 0).
    """
    with pytest.raises(Exception):
        randomize_decimal(exponent=1)


def test_randomize_decimal_random_behavior_is_consistent():
    """
    Mock random.uniform → ověření deterministického chování.
    """
    original_uniform = random.uniform

    try:
        # uniform vrátí vždy 123.456
        random.uniform = lambda a, b: 123.456

        result = randomize_decimal(min_value=0.0, max_value=1000.0, exponent=-2)
        assert result == Decimal("123.46")  # zaokrouhleno na dvě desetinná místa

    finally:
        random.uniform = original_uniform

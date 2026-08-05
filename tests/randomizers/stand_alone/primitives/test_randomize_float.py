import random
import pytest

# Target
from src.simplibs.randomize.randomizers.stand_alone.primitives.randomize_float import (
    randomize_float
)


def test_randomize_float_default_range():
    """
    Defaultní rozsah je 0.0–1000.0, ndigits = 2 → výsledek musí být float.
    """
    result = randomize_float()
    assert isinstance(result, float)
    assert 0.0 <= result <= 1000.0
    # zaokrouhlení na 2 desetinná místa
    assert round(result, 2) == result


def test_randomize_float_min_equals_max():
    """
    Pokud min_value == max_value → výsledek musí být přesně tato hodnota.
    """
    result = randomize_float(min_value=10.0, max_value=10.0, ndigits=2)
    assert result == 10.0


def test_randomize_float_ndigits_zero():
    """
    ndigits = 0 → výsledek musí být zaokrouhlen na celé číslo.
    """
    result = randomize_float(min_value=0.0, max_value=10.0, ndigits=0)
    assert isinstance(result, float)
    assert result == round(result, 0)


def test_randomize_float_invalid_min_type():
    """
    min_value musí být numeric → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_float(min_value="0.0")


def test_randomize_float_invalid_max_type():
    """
    max_value musí být numeric → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_float(max_value="100.0")


def test_randomize_float_invalid_ndigits_type():
    """
    ndigits musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_float(ndigits="2")


def test_randomize_float_invalid_range_min_greater_than_max():
    """
    min_value > max_value → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_float(min_value=10.0, max_value=5.0)


def test_randomize_float_invalid_ndigits_negative():
    """
    ndigits < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_float(ndigits=-1)


def test_randomize_float_random_behavior_is_consistent():
    """
    Mock random.uniform → ověření deterministického chování.
    """
    original_uniform = random.uniform

    try:
        # uniform vrátí vždy 123.456
        random.uniform = lambda a, b: 123.456

        result = randomize_float(min_value=0.0, max_value=1000.0, ndigits=2)
        assert result == 123.46  # zaokrouhleno na dvě desetinná místa

    finally:
        random.uniform = original_uniform

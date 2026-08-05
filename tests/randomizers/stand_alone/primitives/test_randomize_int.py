import random
import pytest

# Target
from src.simplibs.randomize.randomizers.stand_alone.primitives.randomize_int import (
    randomize_int
)


def test_randomize_int_default_range():
    """
    Defaultní rozsah je 0–1000 → výsledek musí být int v rozsahu.
    """
    result = randomize_int()
    assert isinstance(result, int)
    assert 0 <= result <= 1000


def test_randomize_int_min_equals_max():
    """
    Pokud min_value == max_value → výsledek musí být přesně tato hodnota.
    """
    result = randomize_int(min_value=10, max_value=10)
    assert result == 10


def test_randomize_int_invalid_min_type():
    """
    min_value musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_int(min_value="0")


def test_randomize_int_invalid_max_type():
    """
    max_value musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_int(max_value="100")


def test_randomize_int_invalid_range_min_greater_than_max():
    """
    min_value > max_value → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_int(min_value=10, max_value=5)


def test_randomize_int_random_behavior_is_consistent():
    """
    Mock random.randint → ověření deterministického chování.
    """
    original_randint = random.randint

    try:
        # randint vrátí vždy 42
        random.randint = lambda a, b: 42

        result = randomize_int(min_value=0, max_value=100)
        assert result == 42

    finally:
        random.randint = original_randint

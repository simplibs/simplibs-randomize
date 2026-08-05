import random
import pytest

# Target
from src.simplibs.randomize.randomizers.stand_alone.primitives.randomize_bool import (
    randomize_bool
)


def test_randomize_bool_default_probability():
    """
    Defaultní pravděpodobnost je 0.5 → výsledek musí být bool.
    """
    result = randomize_bool()
    assert isinstance(result, bool)


def test_randomize_bool_true_probability_zero():
    """
    true_probability = 0.0 → výsledek musí být vždy False.
    """
    for _ in range(50):
        assert randomize_bool(true_probability=0.0) is False


def test_randomize_bool_true_probability_one():
    """
    true_probability = 1.0 → výsledek musí být vždy True.
    """
    for _ in range(50):
        assert randomize_bool(true_probability=1.0) is True


def test_randomize_bool_probability_mid_values():
    """
    true_probability = 0.25 / 0.75 → výsledek musí být bool.
    (Ne testujeme statistiku, jen typ.)
    """
    for p in (0.25, 0.75):
        result = randomize_bool(true_probability=p)
        assert isinstance(result, bool)


def test_randomize_bool_invalid_type():
    """
    Pokud typ není float → musí se vyvolat validační chyba.
    """
    with pytest.raises(Exception):
        randomize_bool(true_probability="0.5")  # str místo float


def test_randomize_bool_invalid_range_low():
    """
    Hodnota < 0.0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_bool(true_probability=-0.1)


def test_randomize_bool_invalid_range_high():
    """
    Hodnota > 1.0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_bool(true_probability=1.1)


def test_randomize_bool_random_behavior_is_consistent():
    """
    Ověření, že random.random() < p funguje deterministicky při mocku.
    """
    # Mock: random.random() vrátí 0.3 → True pokud p > 0.3
    original_random = random.random
    random.random = lambda: 0.3

    assert randomize_bool(true_probability=0.2) is False
    assert randomize_bool(true_probability=0.3) is False
    assert randomize_bool(true_probability=0.4) is True

    # Restore
    random.random = original_random

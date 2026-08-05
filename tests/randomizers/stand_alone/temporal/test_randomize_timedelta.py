import random
import pytest
from datetime import timedelta

# Target
from src.simplibs.randomize.randomizers.stand_alone.temporal.randomize_timedelta import (
    randomize_timedelta
)


def test_randomize_timedelta_default_range():
    """
    Defaultní rozsah je 0 až 30 dní (v sekundách).
    """
    result = randomize_timedelta()
    assert isinstance(result, timedelta)

    max_seconds = 60 * 60 * 24 * 30
    assert timedelta(seconds=0) <= result <= timedelta(seconds=max_seconds)


def test_randomize_timedelta_min_equals_max():
    """
    Pokud min_seconds == max_seconds → výsledek musí být přesně tato hodnota.
    """
    result = randomize_timedelta(min_seconds=100, max_seconds=100)
    assert result == timedelta(seconds=100)


def test_randomize_timedelta_invalid_min_type():
    """
    min_seconds musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_timedelta(min_seconds="0")


def test_randomize_timedelta_invalid_max_type():
    """
    max_seconds musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_timedelta(max_seconds="100")


def test_randomize_timedelta_invalid_min_negative():
    """
    min_seconds < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_timedelta(min_seconds=-1)


def test_randomize_timedelta_invalid_max_negative():
    """
    max_seconds < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_timedelta(max_seconds=-5)


def test_randomize_timedelta_invalid_min_greater_than_max():
    """
    min_seconds > max_seconds → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_timedelta(min_seconds=10, max_seconds=5)


def test_randomize_timedelta_random_behavior_is_consistent():
    """
    Mock random.randint → deterministické chování.
    """
    original_randint = random.randint

    try:
        # randint vrátí vždy 42
        random.randint = lambda a, b: 42

        result = randomize_timedelta(min_seconds=0, max_seconds=100)
        assert result == timedelta(seconds=42)

    finally:
        random.randint = original_randint

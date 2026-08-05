import random
import pytest
from datetime import time

# Target
from src.simplibs.randomize.randomizers.stand_alone.temporal.randomize_time import (
    randomize_time
)


def test_randomize_time_default_range():
    """
    Defaultní rozsah je 0–23 hodin → výsledek musí být time.
    """
    result = randomize_time()
    assert isinstance(result, time)
    assert 0 <= result.hour <= 23
    assert 0 <= result.minute <= 59
    assert 0 <= result.second <= 59


def test_randomize_time_min_equals_max():
    """
    Pokud min_hour == max_hour → hodina musí být přesně tato hodnota.
    """
    result = randomize_time(min_hour=12, max_hour=12)
    assert result.hour == 12
    assert 0 <= result.minute <= 59
    assert 0 <= result.second <= 59


def test_randomize_time_invalid_min_type():
    """
    min_hour musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_time(min_hour="0")


def test_randomize_time_invalid_max_type():
    """
    max_hour musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_time(max_hour="23")


def test_randomize_time_invalid_min_negative():
    """
    min_hour < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_time(min_hour=-1)


def test_randomize_time_invalid_max_out_of_range():
    """
    max_hour > 23 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_time(max_hour=24)


def test_randomize_time_invalid_min_greater_than_max():
    """
    min_hour > max_hour → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_time(min_hour=10, max_hour=5)


def test_randomize_time_random_behavior_is_consistent():
    """
    Mock random.randint → deterministické chování.
    """
    original_randint = random.randint

    try:
        # randint vrátí vždy 5
        random.randint = lambda a, b: 5

        result = randomize_time(min_hour=0, max_hour=23)

        # hour = 5, minute = 5, second = 5
        assert result == time(5, 5, 5)

    finally:
        random.randint = original_randint

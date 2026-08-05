import random
import pytest
from datetime import date, timedelta

# Target
from src.simplibs.randomize.randomizers.stand_alone.temporal.randomize_date import (
    randomize_date
)


def test_randomize_date_default_range():
    """
    Defaultní rozsah je 2020-01-01 až 2025-12-31.
    """
    result = randomize_date()
    assert isinstance(result, date)
    assert date(2020, 1, 1) <= result <= date(2025, 12, 31)


def test_randomize_date_min_equals_max():
    """
    Pokud start == end → výsledek musí být přesně toto datum.
    """
    d = date(2022, 5, 17)
    result = randomize_date(start=d, end=d)
    assert result == d


def test_randomize_date_invalid_start_type():
    """
    start musí být date → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_date(start="2020-01-01")


def test_randomize_date_invalid_end_type():
    """
    end musí být date → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_date(end="2025-12-31")


def test_randomize_date_invalid_range_start_greater_than_end():
    """
    start > end → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_date(start=date(2025, 1, 1), end=date(2020, 1, 1))


def test_randomize_date_random_behavior_is_consistent():
    """
    Mock random.randint → deterministické chování.
    """
    original_randint = random.randint

    try:
        # randint vrátí vždy 10
        random.randint = lambda a, b: 10

        start = date(2020, 1, 1)
        end = date(2020, 1, 31)
        result = randomize_date(start=start, end=end)

        # start + 10 dní
        assert result == start + timedelta(days=10)

    finally:
        random.randint = original_randint

import random
import pytest
from datetime import datetime, timedelta

# Target
from src.simplibs.randomize.randomizers.stand_alone.temporal.randomize_datetime import (
    randomize_datetime
)


def test_randomize_datetime_default_range():
    """
    Defaultní rozsah je 2020-01-01 00:00:00 až 2025-12-31 00:00:00.
    """
    result = randomize_datetime()
    assert isinstance(result, datetime)
    assert datetime(2020, 1, 1) <= result <= datetime(2025, 12, 31)


def test_randomize_datetime_min_equals_max():
    """
    Pokud start == end → výsledek musí být přesně tento datetime.
    """
    d = datetime(2022, 5, 17, 12, 30, 45)
    result = randomize_datetime(start=d, end=d)
    assert result == d


def test_randomize_datetime_invalid_start_type():
    """
    start musí být datetime → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_datetime(start="2020-01-01")


def test_randomize_datetime_invalid_end_type():
    """
    end musí být datetime → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_datetime(end="2025-12-31")


def test_randomize_datetime_invalid_range_start_greater_than_end():
    """
    start > end → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_datetime(
            start=datetime(2025, 1, 1),
            end=datetime(2020, 1, 1)
        )


def test_randomize_datetime_random_behavior_is_consistent():
    """
    Mock random.randint → deterministické chování.
    """
    original_randint = random.randint

    try:
        # randint vrátí vždy 3600 (1 hodina)
        random.randint = lambda a, b: 3600

        start = datetime(2020, 1, 1, 0, 0, 0)
        end = datetime(2020, 1, 2, 0, 0, 0)  # rozdíl 86400 sekund

        result = randomize_datetime(start=start, end=end)

        # start + 3600 sekund → 2020-01-01 01:00:00
        assert result == start + timedelta(seconds=3600)

    finally:
        random.randint = original_randint

import random
import pytest

# Target
from src.simplibs.randomize.randomizers.stand_alone.primitives.randomize_bytes import (
    randomize_bytes
)


def test_randomize_bytes_default_range():
    """
    Defaultní rozsah je 5–15 → výsledek musí být bytes a délka v rozsahu.
    """
    result = randomize_bytes()
    assert isinstance(result, bytes)
    assert 5 <= len(result) <= 15


def test_randomize_bytes_min_equals_max():
    """
    Pokud min_length == max_length → délka musí být přesně tato hodnota.
    """
    result = randomize_bytes(min_length=10, max_length=10)
    assert isinstance(result, bytes)
    assert len(result) == 10


def test_randomize_bytes_zero_length():
    """
    Pokud min_length = max_length = 0 → výsledek musí být prázdné bytes.
    """
    result = randomize_bytes(min_length=0, max_length=0)
    assert result == b""


def test_randomize_bytes_invalid_type_min():
    """
    min_length musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_bytes(min_length="5", max_length=10)


def test_randomize_bytes_invalid_type_max():
    """
    max_length musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_bytes(min_length=5, max_length="10")


def test_randomize_bytes_negative_min():
    """
    min_length < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_bytes(min_length=-1, max_length=10)


def test_randomize_bytes_negative_max():
    """
    max_length < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_bytes(min_length=0, max_length=-5)


def test_randomize_bytes_min_greater_than_max():
    """
    min_length > max_length → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_bytes(min_length=10, max_length=5)


def test_randomize_bytes_random_behavior_is_consistent():
    """
    Mock random.randint → ověření deterministického chování.
    """
    original_randint = random.randint
    original_randbytes = random.randbytes

    try:
        # randint vrátí vždy 7
        random.randint = lambda a, b: 7
        # randbytes vrátí přesně 7 nulových bytů
        random.randbytes = lambda length: b"\x00" * length

        result = randomize_bytes(min_length=5, max_length=15)
        assert result == b"\x00" * 7
        assert len(result) == 7

    finally:
        # Restore
        random.randint = original_randint
        random.randbytes = original_randbytes

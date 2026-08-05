import random
import pytest
import string

# Target
from src.simplibs.randomize.randomizers.stand_alone.primitives.randomize_str import (
    randomize_str
)


def test_randomize_str_default_range():
    """
    Defaultní rozsah je 5–15 → výsledek musí být str a délka v rozsahu.
    """
    result = randomize_str()
    assert isinstance(result, str)
    assert 5 <= len(result) <= 15


def test_randomize_str_min_equals_max():
    """
    Pokud min_length == max_length → délka musí být přesně tato hodnota.
    """
    result = randomize_str(min_length=10, max_length=10)
    assert isinstance(result, str)
    assert len(result) == 10


def test_randomize_str_zero_length():
    """
    Pokud min_length = max_length = 0 → výsledek musí být prázdný string.
    """
    result = randomize_str(min_length=0, max_length=0)
    assert result == ""


def test_randomize_str_custom_alphabet():
    """
    Ověření, že se používá vlastní alphabet.
    """
    alphabet = "XYZ"
    result = randomize_str(min_length=5, max_length=5, alphabet=alphabet)
    assert set(result).issubset(set(alphabet))


def test_randomize_str_invalid_min_type():
    """
    min_length musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_str(min_length="5")


def test_randomize_str_invalid_max_type():
    """
    max_length musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_str(max_length="10")


def test_randomize_str_invalid_min_negative():
    """
    min_length < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_str(min_length=-1)


def test_randomize_str_invalid_max_negative():
    """
    max_length < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_str(max_length=-5)


def test_randomize_str_invalid_min_greater_than_max():
    """
    min_length > max_length → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_str(min_length=10, max_length=5)


def test_randomize_str_invalid_alphabet_type():
    """
    alphabet musí být str → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_str(alphabet=123)


def test_randomize_str_invalid_alphabet_empty():
    """
    alphabet nesmí být prázdný → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_str(alphabet="")


def test_randomize_str_random_behavior_is_consistent():
    """
    Mock random.randint + random.choices → ověření deterministického chování.
    """
    original_randint = random.randint
    original_choices = random.choices

    try:
        # randint vrátí vždy 4
        random.randint = lambda a, b: 4
        # choices vrátí přesně 4× 'A'
        random.choices = lambda alphabet, k: ["A"] * k

        result = randomize_str(min_length=1, max_length=10, alphabet="ABC")
        assert result == "AAAA"
        assert len(result) == 4

    finally:
        random.randint = original_randint
        random.choices = original_choices

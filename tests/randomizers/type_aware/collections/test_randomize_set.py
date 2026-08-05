import random
import pytest

# Target
from src.simplibs.randomize.randomizers.type_aware.collections.randomize_set import (
    randomize_set
)

# Registries
from src.simplibs.randomize.dictionaries import GLOBAL_RANDOMIZERS

# get_randomizer (budeme monkeypatchovat)
from src.simplibs.randomize.get_randomizer import get_randomizer


def setup_function(_):
    """
    Před každým testem vyčistíme registry.
    """
    GLOBAL_RANDOMIZERS.clear()


def test_randomize_set_default_type():
    """
    Defaultní set_type = set[str] → položky musí být str.
    """
    GLOBAL_RANDOMIZERS[str] = lambda: "X"

    result = randomize_set()
    assert isinstance(result, set)
    assert all(isinstance(x, str) for x in result)
    assert all(x == "X" for x in result)


def test_randomize_set_custom_type_int():
    """
    set[int] → položky musí být int.
    """
    GLOBAL_RANDOMIZERS[int] = lambda: 999

    result = randomize_set(set_type=set[int], min_length=3, max_length=3)
    assert len(result) == 3
    assert all(x == 999 for x in result)


def test_randomize_set_min_equals_max():
    """
    Pokud min_length == max_length → přesná délka.
    """
    GLOBAL_RANDOMIZERS[str] = lambda: "A"

    result = randomize_set(set_type=set[str], min_length=5, max_length=5)
    assert len(result) == 5


def test_randomize_set_zero_length():
    """
    Pokud min_length = max_length = 0 → prázdná množina.
    """
    GLOBAL_RANDOMIZERS[str] = lambda: "A"

    result = randomize_set(set_type=set[str], min_length=0, max_length=0)
    assert result == set()


def test_randomize_set_invalid_origin():
    """
    set_type musí mít origin set → jinak validační chyba.
    """
    with pytest.raises(Exception):
        randomize_set(set_type=list[str])


def test_randomize_set_invalid_args_len():
    """
    set_type musí mít přesně jeden typový argument.
    """
    with pytest.raises(Exception):
        randomize_set(set_type=set[str, int])


def test_randomize_set_invalid_min_type():
    """
    min_length musí být int.
    """
    with pytest.raises(Exception):
        randomize_set(set_type=set[str], min_length="1")


def test_randomize_set_invalid_max_type():
    """
    max_length musí být int.
    """
    with pytest.raises(Exception):
        randomize_set(set_type=set[str], max_length="5")


def test_randomize_set_invalid_attempts_type():
    """
    max_attempts musí být int.
    """
    with pytest.raises(Exception):
        randomize_set(set_type=set[str], max_attempts="50")


def test_randomize_set_invalid_min_negative():
    """
    min_length < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_set(set_type=set[str], min_length=-1)


def test_randomize_set_invalid_max_negative():
    """
    max_length < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_set(set_type=set[str], max_length=-5)


def test_randomize_set_invalid_attempts_negative():
    """
    max_attempts < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_set(set_type=set[str], max_attempts=-1)


def test_randomize_set_invalid_min_greater_than_max():
    """
    min_length > max_length → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_set(set_type=set[str], min_length=10, max_length=5)


def test_randomize_set_random_behavior_is_consistent():
    """
    Mock random.randint + mock get_randomizer → deterministické chování.
    """
    original_randint = random.randint
    original_get_randomizer = get_randomizer

    try:
        # randint vrátí vždy 3 → target_length = 3
        random.randint = lambda a, b: 3

        # get_randomizer vrátí deterministický randomizér
        def fake_randomizer(_type):
            if _type is str:
                return lambda: "KEY"
            if _type is int:
                return lambda: 999
            return lambda: "X"

        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = fake_randomizer

        result = randomize_set(set_type=set[str], min_length=1, max_length=10)

        # množina obsahuje 3 identické prvky → set má délku 1
        assert result == {"KEY"}

    finally:
        # restore
        random.randint = original_randint
        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = original_get_randomizer


def test_randomize_set_value_type_name_injected():
    """
    Dekorátor value_type_name musí doplnit set_type do kwargs.
    """

    @value_type_name("set_type")
    def fake_randomizer(*, set_type):
        return set_type

    GLOBAL_RANDOMIZERS[set] = fake_randomizer

    result = randomize_set(set_type=set[str])
    assert result is set[str]

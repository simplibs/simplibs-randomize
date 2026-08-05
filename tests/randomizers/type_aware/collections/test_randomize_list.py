import random
import pytest
from typing import Any

# Target
from src.simplibs.randomize.randomizers.type_aware.collections.randomize_list import (
    randomize_list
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


def test_randomize_list_default_type():
    """
    Defaultní list_type = list → interně se přemapuje na list[str].
    """
    GLOBAL_RANDOMIZERS[str] = lambda: "X"

    result = randomize_list()
    assert isinstance(result, list)
    assert all(isinstance(x, str) for x in result)
    assert all(x == "X" for x in result)


def test_randomize_list_custom_type_str_int():
    """
    list[int] → položky musí být int.
    """
    GLOBAL_RANDOMIZERS[int] = lambda: 999

    result = randomize_list(list_type=list[int], min_length=3, max_length=3)
    assert len(result) == 3
    assert all(x == 999 for x in result)


def test_randomize_list_min_equals_max():
    """
    Pokud min_length == max_length → přesná délka.
    """
    GLOBAL_RANDOMIZERS[str] = lambda: "A"

    result = randomize_list(list_type=list[str], min_length=5, max_length=5)
    assert len(result) == 5


def test_randomize_list_zero_length():
    """
    Pokud min_length = max_length = 0 → prázdný list.
    """
    GLOBAL_RANDOMIZERS[str] = lambda: "A"

    result = randomize_list(list_type=list[str], min_length=0, max_length=0)
    assert result == []


def test_randomize_list_invalid_origin():
    """
    list_type musí mít origin list → jinak validační chyba.
    """
    with pytest.raises(Exception):
        randomize_list(list_type=dict[str, int])


def test_randomize_list_invalid_args_len():
    """
    list_type musí mít přesně jeden typový argument.
    """
    with pytest.raises(Exception):
        randomize_list(list_type=list[str, int])


def test_randomize_list_invalid_min_type():
    """
    min_length musí být int.
    """
    with pytest.raises(Exception):
        randomize_list(list_type=list[str], min_length="1")


def test_randomize_list_invalid_max_type():
    """
    max_length musí být int.
    """
    with pytest.raises(Exception):
        randomize_list(list_type=list[str], max_length="5")


def test_randomize_list_invalid_min_negative():
    """
    min_length < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_list(list_type=list[str], min_length=-1)


def test_randomize_list_invalid_max_negative():
    """
    max_length < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_list(list_type=list[str], max_length=-5)


def test_randomize_list_invalid_min_greater_than_max():
    """
    min_length > max_length → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_list(list_type=list[str], min_length=10, max_length=5)


def test_randomize_list_random_behavior_is_consistent():
    """
    Mock random.randint + mock get_randomizer → deterministické chování.
    """
    original_randint = random.randint
    original_get_randomizer = get_randomizer

    try:
        # randint vrátí vždy 3 → délka listu bude 3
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

        result = randomize_list(list_type=list[str], min_length=1, max_length=10)

        assert result == ["KEY", "KEY", "KEY"]

    finally:
        # restore
        random.randint = original_randint
        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = original_get_randomizer


def test_randomize_list_value_type_name_injected():
    """
    Dekorátor value_type_name musí doplnit list_type do kwargs.
    """

    @value_type_name("list_type")
    def fake_randomizer(*, list_type):
        return list_type

    GLOBAL_RANDOMIZERS[list] = fake_randomizer

    result = randomize_list(list_type=list[str])
    assert result is list[str]

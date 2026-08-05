import random
import pytest
from typing import Any, get_origin, get_args

# Target
from src.simplibs.randomize.randomizers.type_aware.collections.randomize_dict import (
    randomize_dict
)

# Outers used inside randomize_dict
from src.simplibs.randomize.get_randomizer import get_randomizer


def test_randomize_dict_default_type():
    """
    Defaultní dict_type = dict → interně se přemapuje na dict[str, str].
    """
    result = randomize_dict()
    assert isinstance(result, dict)

    # klíče i hodnoty musí být str
    for k, v in result.items():
        assert isinstance(k, str)
        assert isinstance(v, str)


def test_randomize_dict_custom_type_str_int():
    """
    dict[str, int] → klíče str, hodnoty int.
    """
    result = randomize_dict(dict_type=dict[str, int], min_length=3, max_length=3)
    assert isinstance(result, dict)
    assert len(result) == 3

    for k, v in result.items():
        assert isinstance(k, str)
        assert isinstance(v, int)


def test_randomize_dict_min_equals_max():
    """
    Pokud min_length == max_length → přesná délka.
    """
    result = randomize_dict(dict_type=dict[str, str], min_length=5, max_length=5)
    assert len(result) == 5


def test_randomize_dict_zero_length():
    """
    Pokud min_length = max_length = 0 → prázdný dict.
    """
    result = randomize_dict(dict_type=dict[str, str], min_length=0, max_length=0)
    assert result == {}


def test_randomize_dict_invalid_dict_type_origin():
    """
    dict_type musí mít origin dict → jinak validační chyba.
    """
    with pytest.raises(Exception):
        randomize_dict(dict_type=list[str])


def test_randomize_dict_invalid_dict_type_args_len():
    """
    dict_type musí mít přesně dva typové argumenty.
    """
    with pytest.raises(Exception):
        randomize_dict(dict_type=dict[str])  # jen jeden typ


def test_randomize_dict_invalid_min_type():
    """
    min_length musí být int.
    """
    with pytest.raises(Exception):
        randomize_dict(dict_type=dict[str, str], min_length="1")


def test_randomize_dict_invalid_max_type():
    """
    max_length musí být int.
    """
    with pytest.raises(Exception):
        randomize_dict(dict_type=dict[str, str], max_length="5")


def test_randomize_dict_invalid_min_negative():
    """
    min_length < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_dict(dict_type=dict[str, str], min_length=-1)


def test_randomize_dict_invalid_max_negative():
    """
    max_length < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_dict(dict_type=dict[str, str], max_length=-5)


def test_randomize_dict_invalid_min_greater_than_max():
    """
    min_length > max_length → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_dict(dict_type=dict[str, str], min_length=10, max_length=5)


def test_randomize_dict_random_behavior_is_consistent():
    """
    Mock random.randint + mock get_randomizer → deterministické chování.
    """
    original_randint = random.randint
    original_get_randomizer = get_randomizer

    try:
        # randint vrátí vždy 3 → délka dictu bude 3
        random.randint = lambda a, b: 3

        # get_randomizer vrátí funkci, která generuje deterministické hodnoty
        def fake_randomizer(_type):
            if _type is str:
                return lambda: "KEY"
            if _type is int:
                return lambda: 999
            return lambda: "X"

        # monkeypatch get_randomizer
        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = fake_randomizer

        result = randomize_dict(dict_type=dict[str, int], min_length=1, max_length=10)

        assert len(result) == 1
        assert list(result.values()) == [999]

        # přesnější kontrola: všechny hodnoty jsou 999
        for v in result.values():
            assert v == 999

    finally:
        # restore
        random.randint = original_randint
        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = original_get_randomizer


def test_randomize_dict_value_type_name_injected():
    @value_type_name("dict_type")
    def fake_randomizer(*, dict_type):
        return dict_type

    from src.simplibs.randomize.dictionaries import GLOBAL_RANDOMIZERS
    GLOBAL_RANDOMIZERS.clear()
    GLOBAL_RANDOMIZERS[dict] = fake_randomizer

    result = randomize_dict(dict_type=dict[str, int])
    assert result is dict[str, int]


def test_randomize_dict_randomizer_not_found():
    with pytest.raises(Exception):
        randomize_dict(dict_type=dict[int, float])

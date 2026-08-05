import random
import pytest
from typing import Any, Union, get_args
from types import UnionType

# Target
from src.simplibs.randomize.randomizers.type_aware.special.randomize_union import (
    randomize_union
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


# ---------------------------------------------------------
# 1) Fallback chování
# ---------------------------------------------------------

def test_randomize_union_fallback_uniontype():
    """
    Pokud union_type je UnionType → randomize_union vrací None.
    """
    assert randomize_union(UnionType) is None


def test_randomize_union_fallback_union():
    """
    Pokud union_type je Union → randomize_union vrací None.
    """
    assert randomize_union(Union) is None


def test_randomize_union_fallback_any():
    """
    Pokud union_type je Any → randomize_union vrací None.
    """
    assert randomize_union[Any] is None


# ---------------------------------------------------------
# 2) Validace
# ---------------------------------------------------------

def test_randomize_union_invalid_not_union():
    """
    union_type musí být UnionType → jinak validační chyba.
    """
    with pytest.raises(Exception):
        randomize_union(int)


def test_randomize_union_invalid_no_args():
    """
    Union bez args → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_union(UnionType[()])  # prázdné args


def test_randomize_union_invalid_none_probability_type():
    """
    none_probability musí být float.
    """
    with pytest.raises(Exception):
        randomize_union(Union[int, str], none_probability="0.5")


def test_randomize_union_invalid_none_probability_range_low():
    """
    none_probability < 0 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_union(Union[int, str], none_probability=-0.1)


def test_randomize_union_invalid_none_probability_range_high():
    """
    none_probability > 1 → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_union(Union[int, str], none_probability=1.1)


def test_randomize_union_invalid_only_none():
    """
    Union obsahující pouze None → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_union(Union[None])


# ---------------------------------------------------------
# 3) Happy path
# ---------------------------------------------------------

def test_randomize_union_simple():
    """
    Union[int, str] → randomizér musí vrátit hodnotu jednoho z typů.
    """
    GLOBAL_RANDOMIZERS[int] = lambda: 111
    GLOBAL_RANDOMIZERS[str] = lambda: "AAA"

    result = randomize_union(Union[int, str], none_probability=0.0)
    assert result in (111, "AAA")


# ---------------------------------------------------------
# 4) None probability
# ---------------------------------------------------------

def test_randomize_union_none_probability_triggered():
    """
    Pokud Union obsahuje None a random.random < none_probability → vrací None.
    """
    GLOBAL_RANDOMIZERS[int] = lambda: 111

    original_random = random.random
    try:
        random.random = lambda: 0.0  # vždy menší než none_probability

        result = randomize_union(Union[int, None], none_probability=0.5)
        assert result is None

    finally:
        random.random = original_random


def test_randomize_union_none_probability_not_triggered():
    """
    Pokud random.random >= none_probability → generuje se hodnota.
    """
    GLOBAL_RANDOMIZERS[int] = lambda: 111

    original_random = random.random
    try:
        random.random = lambda: 1.0  # vždy větší než none_probability

        result = randomize_union(Union[int, None], none_probability=0.5)
        assert result == 111

    finally:
        random.random = original_random


# ---------------------------------------------------------
# 5) Deterministické chování (mock randint + mock get_randomizer)
# ---------------------------------------------------------

def test_randomize_union_random_behavior_is_consistent():
    """
    Mock random.choice + mock get_randomizer → deterministické chování.
    """
    original_choice = random.choice
    original_get_randomizer = get_randomizer

    try:
        # choice vždy vybere první generátor
        random.choice = lambda seq: seq[0]

        # get_randomizer vrátí deterministické randomizéry
        def fake_randomizer(_type):
            if _type is int:
                return lambda: 111
            if _type is str:
                return lambda: "AAA"
            return lambda: "X"

        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = fake_randomizer

        result = randomize_union(Union[int, str], none_probability=0.0)
        assert result == 111

    finally:
        random.choice = original_choice
        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = original_get_randomizer


# ---------------------------------------------------------
# 6) Dekorátor value_type_name
# ---------------------------------------------------------

def test_randomize_union_value_type_name_injected():
    """
    Dekorátor value_type_name musí doplnit union_type do kwargs.
    """

    @value_type_name("union_type")
    def fake_randomizer(*, union_type):
        return union_type

    GLOBAL_RANDOMIZERS[int] = fake_randomizer

    # Union[int] → jediný typ → použije se fake_randomizer
    result = randomize_union(Union[int], none_probability=0.0)
    assert result is Union[int]

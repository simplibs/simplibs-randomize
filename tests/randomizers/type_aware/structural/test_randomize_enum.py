import random
import pytest
from enum import Enum, EnumType
from typing import Any

# Target
from src.simplibs.randomize.randomizers.type_aware.special.randomize_enum import (
    randomize_enum
)

# Dekorátor
from src.simplibs.randomize.tools.value_type_name import value_type_name


# ---------------------------------------------------------
# Pomocné enumy pro testování
# ---------------------------------------------------------

class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


class Single(Enum):
    ONLY = 1


# ---------------------------------------------------------
# 1) Fallback chování
# ---------------------------------------------------------

def test_randomize_enum_fallback_enum():
    """
    Pokud enum_type je Enum → randomize_enum vrací None.
    """
    assert randomize_enum(Enum) is None


def test_randomize_enum_fallback_enumtype():
    """
    Pokud enum_type je EnumType → randomize_enum vrací None.
    """
    assert randomize_enum(EnumType) is None


def test_randomize_enum_fallback_any():
    """
    Pokud enum_type je Any → randomize_enum vrací None.
    """
    assert randomize_enum[Any] is None


# ---------------------------------------------------------
# 2) Validace
# ---------------------------------------------------------

def test_randomize_enum_invalid_not_class():
    """
    enum_type musí být třída → jinak validační chyba.
    """
    with pytest.raises(Exception):
        randomize_enum("not-a-class")


def test_randomize_enum_invalid_not_enum():
    """
    enum_type musí být subclass Enum → jinak validační chyba.
    """
    class NotEnum:
        pass

    with pytest.raises(Exception):
        randomize_enum(NotEnum)


def test_randomize_enum_invalid_no_members():
    """
    Enum bez členů → validační chyba.
    """
    class Empty(Enum):
        pass

    with pytest.raises(Exception):
        randomize_enum(Empty)


def test_randomize_enum_invalid_exclude_not_iterable():
    """
    exclude musí být iterable nebo None.
    """
    with pytest.raises(Exception):
        randomize_enum(Color, exclude=123)


def test_randomize_enum_invalid_exclude_wrong_member():
    """
    exclude musí obsahovat pouze členy daného Enum.
    """
    with pytest.raises(Exception):
        randomize_enum(Color, exclude=[Single.ONLY])


def test_randomize_enum_invalid_exclude_all_members():
    """
    exclude nesmí obsahovat všechny členy Enum.
    """
    with pytest.raises(Exception):
        randomize_enum(Color, exclude=list(Color))


# ---------------------------------------------------------
# 3) Happy path
# ---------------------------------------------------------

def test_randomize_enum_simple():
    """
    Color → musí vrátit jeden z členů Color.
    """
    result = randomize_enum(Color)
    assert result in list(Color)


def test_randomize_enum_exclude_some():
    """
    exclude musí odstranit některé členy z výběru.
    """
    result = randomize_enum(Color, exclude=[Color.RED])
    assert result in {Color.GREEN, Color.BLUE}


# ---------------------------------------------------------
# 4) Deterministické chování
# ---------------------------------------------------------

def test_randomize_enum_random_behavior_is_consistent():
    """
    Mock random.choice → deterministické chování.
    """
    original_choice = random.choice

    try:
        random.choice = lambda seq: seq[0]  # vždy vybere první

        result = randomize_enum(Color)
        assert result == Color.RED

    finally:
        random.choice = original_choice


# ---------------------------------------------------------
# 5) Dekorátor value_type_name
# ---------------------------------------------------------

def test_randomize_enum_value_type_name_injected():
    """
    Dekorátor value_type_name musí doplnit enum_type do kwargs.
    """

    @value_type_name("enum_type")
    def fake_randomizer(*, enum_type):
        return enum_type

    # monkeypatch registr
    from src.simplibs.randomize.dictionaries import GLOBAL_RANDOMIZERS
    GLOBAL_RANDOMIZERS.clear()
    GLOBAL_RANDOMIZERS[Color] = fake_randomizer

    result = randomize_enum(Color)
    assert result is Color

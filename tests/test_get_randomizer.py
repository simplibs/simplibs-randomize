import pytest
from typing import Any, get_origin

# Target
from src.simplibs.randomize.get_randomizer import get_randomizer

# Registries
from src.simplibs.randomize.dictionaries import (
    GLOBAL_RANDOMIZERS,
    SUBCLASSES_RANDOMIZERS,
)


def setup_function(_):
    """
    Před každým testem vyčistíme registry.
    """
    GLOBAL_RANDOMIZERS.clear()
    SUBCLASSES_RANDOMIZERS.clear()


def test_get_randomizer_none():
    """
    Pokud value_type je None → vrací None.
    """
    assert get_randomizer(None) is None


def test_get_randomizer_direct_key_match():
    """
    Přímé hledání podle klíče v GLOBAL_RANDOMIZERS.
    """
    GLOBAL_RANDOMIZERS[int] = lambda: 123

    r = get_randomizer(int)
    assert r() == 123


def test_get_randomizer_origin_match():
    """
    Hledání podle origin typu → např. list[int] má origin list.
    """
    GLOBAL_RANDOMIZERS[list] = lambda: "LIST"

    r = get_randomizer(list[int])
    assert r() == "LIST"


def test_get_randomizer_value_type_match():
    """
    Hledání podle typu hodnoty → např. hodnota 10 → typ je int.
    """
    GLOBAL_RANDOMIZERS[int] = lambda: 999

    r = get_randomizer(10)
    assert r() == 999


def test_get_randomizer_subclass_match():
    """
    Hledání podle dědičnosti přes SUBCLASSES_RANDOMIZERS.search().
    """

    class Base:
        pass

    class Child(Base):
        pass

    SUBCLASSES_RANDOMIZERS[Base] = lambda: "OK"

    r = get_randomizer(Child)
    assert r() == "OK"


def test_get_randomizer_no_match_returns_none():
    """
    Pokud se nic nenajde → vrací None.
    """
    assert get_randomizer(str) is None


def test_get_randomizer_priority_direct_over_origin():
    """
    Přímý klíč má přednost před origin typem.
    """
    GLOBAL_RANDOMIZERS[list] = lambda: "ORIGIN"
    GLOBAL_RANDOMIZERS[list[int]] = lambda: "DIRECT"

    r = get_randomizer(list[int])
    assert r() == "DIRECT"


def test_get_randomizer_priority_origin_over_value_type():
    """
    Origin typ má přednost před typem hodnoty.
    """
    GLOBAL_RANDOMIZERS[list] = lambda: "ORIGIN"
    GLOBAL_RANDOMIZERS[int] = lambda: "VALUE"

    r = get_randomizer([1, 2, 3])  # value_type = list → origin = list
    assert r() == "ORIGIN"


def test_get_randomizer_priority_value_type_over_subclass():
    """
    Typ hodnoty má přednost před subclass hledáním.
    """

    class Base:
        pass

    class Child(Base):
        pass

    GLOBAL_RANDOMIZERS[type(Child)] = lambda: "VALUE_TYPE"
    SUBCLASSES_RANDOMIZERS[Base] = lambda: "SUBCLASS"

    r = get_randomizer(Child)
    assert r() == "VALUE_TYPE"


def test_get_randomizer_subclass_only_if_no_other_match():
    """
    Subclass hledání proběhne jen pokud:
    - není přímý klíč
    - není origin match
    - není value_type match
    """
    class Base:
        pass

    class Child(Base):
        pass

    SUBCLASSES_RANDOMIZERS[Base] = lambda: "SUBCLASS"

    r = get_randomizer(Child)
    assert r() == "SUBCLASS"

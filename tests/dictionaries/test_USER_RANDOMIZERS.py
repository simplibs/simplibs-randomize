import pytest

# Target
from src.simplibs.randomize.dictionaries import (
    USER_RANDOMIZERS,
    add_randomizer,
    add_randomizers,
    remove_randomizer,
    remove_randomizers,
)

from src.simplibs.randomize.dictionaries.base_class import RandomizerBase


def test_user_randomizers_is_singleton():
    """
    USER_RANDOMIZERS musí být jediná instance RandomizerBase.
    """
    assert isinstance(USER_RANDOMIZERS, RandomizerBase)


def test_add_randomizer_alias():
    """
    add_randomizer musí přidat položku do USER_RANDOMIZERS.
    """
    USER_RANDOMIZERS.clear()

    add_randomizer("x", lambda: 123)
    assert USER_RANDOMIZERS["x"]() == 123


def test_add_randomizers_alias():
    """
    add_randomizers musí přidat více položek najednou.
    """
    USER_RANDOMIZERS.clear()

    add_randomizers({
        "a": lambda: 1,
        "b": lambda: 2,
    })

    assert USER_RANDOMIZERS["a"]() == 1
    assert USER_RANDOMIZERS["b"]() == 2


def test_remove_randomizer_alias_existing():
    """
    remove_randomizer musí odstranit položku a vrátit původní hodnotu.
    """
    USER_RANDOMIZERS.clear()

    USER_RANDOMIZERS["x"] = lambda: 99
    removed = remove_randomizer("x")

    assert removed() == 99
    assert "x" not in USER_RANDOMIZERS


def test_remove_randomizer_alias_missing():
    """
    remove_randomizer musí vrátit None, pokud klíč neexistuje.
    """
    USER_RANDOMIZERS.clear()

    assert remove_randomizer("missing") is None


def test_remove_randomizers_alias():
    """
    remove_randomizers musí odstranit více klíčů najednou.
    """
    USER_RANDOMIZERS.clear()

    USER_RANDOMIZERS["a"] = lambda: 1
    USER_RANDOMIZERS["b"] = lambda: 2

    remove_randomizers(["a", "missing", "b"])

    assert len(USER_RANDOMIZERS) == 0
    assert list(USER_RANDOMIZERS) == []

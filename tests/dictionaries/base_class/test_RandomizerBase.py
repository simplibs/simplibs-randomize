import pytest

# Target
from src.simplibs.randomize.dictionaries.base_class.RandomizerBase import RandomizerBase

# Validations used inside RandomizerBase
from src.simplibs.randomize.dictionaries.base_class._validations import (
    validate_key_is_none,
    validate_value_is_not_callable,
)


def test_randomizer_base_initial_empty():
    """
    Po vytvoření je registr prázdný.
    """
    r = RandomizerBase()
    assert len(r) == 0
    assert list(r) == []


def test_randomizer_base_setitem_valid():
    """
    __setitem__ uloží klíč a hodnotu, pokud jsou validní.
    """
    r = RandomizerBase()
    r["x"] = lambda: 123

    assert len(r) == 1
    assert r["x"]() == 123


def test_randomizer_base_setitem_invalid_key_none():
    """
    key=None → musí vyvolat validační chybu.
    """
    r = RandomizerBase()

    with pytest.raises(Exception):
        r[None] = lambda: 1


def test_randomizer_base_setitem_invalid_value_not_callable():
    """
    value musí být callable → jinak validační chyba.
    """
    r = RandomizerBase()

    with pytest.raises(Exception):
        r["x"] = 123  # není callable


def test_randomizer_base_getitem():
    """
    __getitem__ vrací uloženou hodnotu.
    """
    r = RandomizerBase()
    r["a"] = lambda: "OK"

    assert r["a"]() == "OK"


def test_randomizer_base_delitem():
    """
    __delitem__ odstraní položku.
    """
    r = RandomizerBase()
    r["a"] = lambda: 1
    del r["a"]

    assert "a" not in r
    assert len(r) == 0


def test_randomizer_base_iter():
    """
    __iter__ vrací iterátor přes klíče.
    """
    r = RandomizerBase()
    r["a"] = lambda: 1
    r["b"] = lambda: 2

    keys = list(iter(r))
    assert keys == ["a", "b"]


def test_randomizer_base_repr():
    """
    __repr__ obsahuje název třídy a vnitřní dict.
    """
    r = RandomizerBase()
    r["x"] = lambda: 1

    text = repr(r)
    assert "RandomizerBase" in text
    assert "'x'" in text


def test_randomizer_base_add_alias():
    """
    add() je alias pro __setitem__.
    """
    r = RandomizerBase()
    r.add("k", lambda: 99)

    assert r["k"]() == 99


def test_randomizer_base_add_many():
    """
    add_many() přidá více položek najednou.
    """
    r = RandomizerBase()
    r.add_many({
        "a": lambda: 1,
        "b": lambda: 2,
    })

    assert r["a"]() == 1
    assert r["b"]() == 2
    assert len(r) == 2


def test_randomizer_base_remove_existing():
    """
    remove() vrací původní hodnotu a smaže ji.
    """
    r = RandomizerBase()
    r["x"] = lambda: 5

    removed = r.remove("x")
    assert removed() == 5
    assert "x" not in r


def test_randomizer_base_remove_non_existing():
    """
    remove() vrací None, pokud klíč neexistuje.
    """
    r = RandomizerBase()
    assert r.remove("missing") is None


def test_randomizer_base_remove_many():
    """
    remove_many() tiše přeskočí neexistující klíče.
    """
    r = RandomizerBase()
    r["a"] = lambda: 1
    r["b"] = lambda: 2

    r.remove_many(["a", "missing", "b"])

    assert len(r) == 0
    assert list(r) == []

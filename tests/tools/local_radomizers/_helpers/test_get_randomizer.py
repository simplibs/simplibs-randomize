import pytest
from typing import get_origin

# Target
from src.simplibs.randomize.tools.local_randomizers._helpers.get_randomizer import (
    get_randomizer as local_get_randomizer
)

# Local registry class
from src.simplibs.randomize.tools.local_randomizers.LocalRandomizers import LocalRandomizers

# Global registries
from src.simplibs.randomize.dictionaries import GLOBAL_RANDOMIZERS, SUBCLASSES_RANDOMIZERS


def setup_function(_):
    """
    Před každým testem vyčistíme registry.
    """
    GLOBAL_RANDOMIZERS.clear()
    SUBCLASSES_RANDOMIZERS.clear()


# ---------------------------------------------------------
# 1) None → None
# ---------------------------------------------------------

def test_local_get_randomizer_none():
    lr = LocalRandomizers()
    assert local_get_randomizer(lr, None) is None


# ---------------------------------------------------------
# 2) Přímé hledání — lokální má přednost
# ---------------------------------------------------------

def test_local_get_randomizer_direct_local_priority():
    lr = LocalRandomizers()
    lr[int] = lambda: "LOCAL"

    GLOBAL_RANDOMIZERS[int] = lambda: "GLOBAL"

    r = local_get_randomizer(lr, int)
    assert r() == "LOCAL"


def test_local_get_randomizer_direct_global_fallback():
    lr = LocalRandomizers()
    GLOBAL_RANDOMIZERS[int] = lambda: "GLOBAL"

    r = local_get_randomizer(lr, int)
    assert r() == "GLOBAL"


# ---------------------------------------------------------
# 3) Origin typ — lokální má přednost
# ---------------------------------------------------------

def test_local_get_randomizer_origin_local_priority():
    lr = LocalRandomizers()
    lr[list] = lambda: "LOCAL"

    GLOBAL_RANDOMIZERS[list] = lambda: "GLOBAL"

    r = local_get_randomizer(lr, list[int])
    assert r() == "LOCAL"


def test_local_get_randomizer_origin_global_fallback():
    lr = LocalRandomizers()
    GLOBAL_RANDOMIZERS[list] = lambda: "GLOBAL"

    r = local_get_randomizer(lr, list[int])
    assert r() == "GLOBAL"


# ---------------------------------------------------------
# 4) Typ hodnoty — lokální má přednost
# ---------------------------------------------------------

def test_local_get_randomizer_value_type_local_priority():
    lr = LocalRandomizers()
    lr[int] = lambda: "LOCAL"

    GLOBAL_RANDOMIZERS[int] = lambda: "GLOBAL"

    r = local_get_randomizer(lr, 10)
    assert r() == "LOCAL"


def test_local_get_randomizer_value_type_global_fallback():
    lr = LocalRandomizers()
    GLOBAL_RANDOMIZERS[int] = lambda: "GLOBAL"

    r = local_get_randomizer(lr, 10)
    assert r() == "GLOBAL"


# ---------------------------------------------------------
# 5) Subclass — lokální má přednost
# ---------------------------------------------------------

def test_local_get_randomizer_subclass_local_priority():
    class Base: pass
    class Child(Base): pass

    lr = LocalRandomizers()
    lr[Base] = lambda: "LOCAL"

    r = local_get_randomizer(lr, Child)
    assert r() == "LOCAL"


def test_local_get_randomizer_subclass_global_fallback():
    class Base: pass
    class Child(Base): pass

    lr = LocalRandomizers()

    SUBCLASSES_RANDOMIZERS[Base] = lambda: "GLOBAL"

    r = local_get_randomizer(lr, Child)
    assert r() == "GLOBAL"


# ---------------------------------------------------------
# 6) Nenalezeno → None
# ---------------------------------------------------------

def test_local_get_randomizer_not_found():
    lr = LocalRandomizers()
    assert local_get_randomizer(lr, str) is None

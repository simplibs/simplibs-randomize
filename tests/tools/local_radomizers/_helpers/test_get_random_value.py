import pytest

# Target
from src.simplibs.randomize.tools.local_randomizers._helpers.get_random_value import (
    get_random_value
)

# Local registry class
from src.simplibs.randomize.tools.local_randomizers.LocalRandomizers import LocalRandomizers

# Global registries
from src.simplibs.randomize.dictionaries import GLOBAL_RANDOMIZERS

# Error types
from src.simplibs.randomize._randomize_validations import (
    raise_randomizer_not_found,
    raise_randomizer_execution_failed,
)


def setup_function(_):
    GLOBAL_RANDOMIZERS.clear()


# ---------------------------------------------------------
# 1) None → None
# ---------------------------------------------------------

def test_get_random_value_none():
    lr = LocalRandomizers()
    assert get_random_value(lr, None) is None


# ---------------------------------------------------------
# 2) Lokální randomizér má přednost
# ---------------------------------------------------------

def test_get_random_value_local_priority():
    lr = LocalRandomizers()
    lr[int] = lambda: 111

    GLOBAL_RANDOMIZERS[int] = lambda: 999

    result = get_random_value(lr, int)
    assert result == 111


# ---------------------------------------------------------
# 3) Globální fallback
# ---------------------------------------------------------

def test_get_random_value_global_fallback():
    lr = LocalRandomizers()
    GLOBAL_RANDOMIZERS[int] = lambda: 999

    result = get_random_value(lr, int)
    assert result == 999


# ---------------------------------------------------------
# 4) Randomizér nenalezen → raise_randomizer_not_found
# ---------------------------------------------------------

def test_get_random_value_not_found():
    lr = LocalRandomizers()

    with pytest.raises(Exception):
        get_random_value(lr, str)


# ---------------------------------------------------------
# 5) Dekorátor value_type_name → doplnění parametru
# ---------------------------------------------------------

def test_get_random_value_value_type_name_injected():
    lr = LocalRandomizers()

    @value_type_name("value_type")
    def fake_randomizer(*, value_type):
        return value_type

    lr[str] = fake_randomizer

    result = get_random_value(lr, str)
    assert result is str


# ---------------------------------------------------------
# 6) kwargs forwarding
# ---------------------------------------------------------

def test_get_random_value_kwargs_forwarding():
    lr = LocalRandomizers()

    def fake_randomizer(*, x, y):
        return x + y

    lr[int] = fake_randomizer

    result = get_random_value(lr, int, x=2, y=3)
    assert result == 5


# ---------------------------------------------------------
# 7) kwargs not overwritten if already present
# ---------------------------------------------------------

def test_get_random_value_value_type_name_not_overwritten():
    lr = LocalRandomizers()

    @value_type_name("value_type")
    def fake_randomizer(*, value_type):
        return value_type

    lr[int] = fake_randomizer

    result = get_random_value(lr, int, value_type="USER")
    assert result == "USER"


# ---------------------------------------------------------
# 8) Výjimka uvnitř randomizéru → raise_randomizer_execution_failed
# ---------------------------------------------------------

def test_get_random_value_randomizer_exception_wrapped():
    lr = LocalRandomizers()

    def bad_randomizer():
        raise ValueError("FAIL")

    lr[int] = bad_randomizer

    with pytest.raises(Exception):
        get_random_value(lr, int)

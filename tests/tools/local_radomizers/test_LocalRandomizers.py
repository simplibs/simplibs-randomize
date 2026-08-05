import pytest

# Target
from src.simplibs.randomize.tools.local_randomizers.LocalRandomizers import LocalRandomizers

# Global registries
from src.simplibs.randomize.dictionaries import GLOBAL_RANDOMIZERS


def setup_function(_):
    GLOBAL_RANDOMIZERS.clear()


# ---------------------------------------------------------
# 1) get_randomizer — lokální priorita
# ---------------------------------------------------------

def test_local_randomizers_get_randomizer_local_priority():
    lr = LocalRandomizers()

    lr[int] = lambda: "LOCAL"
    GLOBAL_RANDOMIZERS[int] = lambda: "GLOBAL"

    r = lr.get_randomizer(int)
    assert r() == "LOCAL"


def test_local_randomizers_get_randomizer_global_fallback():
    lr = LocalRandomizers()

    GLOBAL_RANDOMIZERS[int] = lambda: "GLOBAL"

    r = lr.get_randomizer(int)
    assert r() == "GLOBAL"


def test_local_randomizers_get_randomizer_not_found():
    lr = LocalRandomizers()

    assert lr.get_randomizer(str) is None


# ---------------------------------------------------------
# 2) get_random_value — lokální priorita
# ---------------------------------------------------------

def test_local_randomizers_get_random_value_local_priority():
    lr = LocalRandomizers()

    lr[int] = lambda: 111
    GLOBAL_RANDOMIZERS[int] = lambda: 999

    assert lr.get_random_value(int) == 111


def test_local_randomizers_get_random_value_global_fallback():
    lr = LocalRandomizers()

    GLOBAL_RANDOMIZERS[int] = lambda: 999

    assert lr.get_random_value(int) == 999


def test_local_randomizers_get_random_value_not_found():
    lr = LocalRandomizers()

    with pytest.raises(Exception):
        lr.get_random_value(str)


# ---------------------------------------------------------
# 3) get_random_value — kwargs forwarding
# ---------------------------------------------------------

def test_local_randomizers_get_random_value_kwargs_forwarding():
    lr = LocalRandomizers()

    def fake_randomizer(*, x, y):
        return x + y

    lr[int] = fake_randomizer

    assert lr.get_random_value(int, x=2, y=3) == 5


# ---------------------------------------------------------
# 4) get_random_value — value_type_name decorator
# ---------------------------------------------------------

from src.simplibs.randomize.tools.value_type_name import value_type_name

def test_local_randomizers_get_random_value_value_type_name_injected():
    lr = LocalRandomizers()

    @value_type_name("value_type")
    def fake_randomizer(*, value_type):
        return value_type

    lr[str] = fake_randomizer

    assert lr.get_random_value(str) is str


def test_local_randomizers_get_random_value_value_type_name_not_overwritten():
    lr = LocalRandomizers()

    @value_type_name("value_type")
    def fake_randomizer(*, value_type):
        return value_type

    lr[int] = fake_randomizer

    assert lr.get_random_value(int, value_type="USER") == "USER"


# ---------------------------------------------------------
# 5) get_random_value — wrap výjimky
# ---------------------------------------------------------

def test_local_randomizers_get_random_value_exception_wrapped():
    lr = LocalRandomizers()

    def bad_randomizer():
        raise ValueError("FAIL")

    lr[int] = bad_randomizer

    with pytest.raises(Exception):
        lr.get_random_value(int)


# ---------------------------------------------------------
# 6) bulk_get_random_value — pozicionální varianta
# ---------------------------------------------------------

def test_local_randomizers_bulk_get_random_value_positional():
    lr = LocalRandomizers()

    lr[int] = lambda: 1
    lr[str] = lambda: "A"

    result = lr.bulk_get_random_value(int, str)
    assert result == (1, "A")


# ---------------------------------------------------------
# 7) bulk_get_random_value — dict varianta
# ---------------------------------------------------------

def test_local_randomizers_bulk_get_random_value_dict():
    lr = LocalRandomizers()

    lr[int] = lambda: 1
    lr[str] = lambda: "A"

    result = lr.bulk_get_random_value({"x": int, "y": str})
    assert result == {"x": 1, "y": "A"}


# ---------------------------------------------------------
# 8) bulk_get_random_value — tuple (typ, kwargs)
# ---------------------------------------------------------

def test_local_randomizers_bulk_get_random_value_tuple_kwargs():
    lr = LocalRandomizers()

    def fake_randomizer(*, min):
        return min

    lr[int] = fake_randomizer

    result = lr.bulk_get_random_value((int, {"min": 5}))
    assert result == (5,)


# ---------------------------------------------------------
# 9) bulk_get_randomizer — pozicionální varianta
# ---------------------------------------------------------

def test_local_randomizers_bulk_get_randomizer_positional():
    lr = LocalRandomizers()

    lr[int] = lambda: 1
    lr[str] = lambda: "A"

    result = lr.bulk_get_randomizer(int, str)
    assert result[0]() == 1
    assert result[1]() == "A"


# ---------------------------------------------------------
# 10) bulk_get_randomizer — dict varianta
# ---------------------------------------------------------

def test_local_randomizers_bulk_get_randomizer_dict():
    lr = LocalRandomizers()

    lr[int] = lambda: 1
    lr[str] = lambda: "A"

    result = lr.bulk_get_randomizer({"x": int, "y": str})
    assert result["x"]() == 1
    assert result["y"]() == "A"


# ---------------------------------------------------------
# 11) bulk_get_randomizer — kwargs ignorovány
# ---------------------------------------------------------

def test_local_randomizers_bulk_get_randomizer_kwargs_ignored():
    lr = LocalRandomizers()

    lr[int] = lambda: 1

    result = lr.bulk_get_randomizer((int, {"min": 5}))
    assert result == (lr[int],)

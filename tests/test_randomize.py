import pytest

# Target
from src.simplibs.randomize.randomize.randomize import randomize

# Registries
from src.simplibs.randomize.dictionaries import (
    GLOBAL_RANDOMIZERS,
    SUBCLASSES_RANDOMIZERS,
)

# Exceptions
from src.simplibs.randomize.exceptions import RandomizeError


def setup_function(_):
    """
    Před každým testem vyčistíme registry.
    """
    GLOBAL_RANDOMIZERS.clear()
    SUBCLASSES_RANDOMIZERS.clear()


def test_randomize_none():
    """
    Pokud value_type je None → randomize() vrací None.
    """
    assert randomize(None) is None


def test_randomize_direct_key_match():
    """
    Přímé hledání randomizéru přes GLOBAL_RANDOMIZERS.
    """
    GLOBAL_RANDOMIZERS[int] = lambda: 123
    assert randomize(int) == 123


def test_randomize_origin_match():
    """
    Hledání přes origin typu (např. list[int] → origin list).
    """
    GLOBAL_RANDOMIZERS[list] = lambda: "LIST"
    assert randomize(list[int]) == "LIST"


def test_randomize_value_type_match():
    """
    Hledání podle typu hodnoty (např. hodnota 10 → typ int).
    """
    GLOBAL_RANDOMIZERS[int] = lambda: 999
    assert randomize(10) == 999


def test_randomize_subclass_match():
    """
    Hledání přes SUBCLASSES_RANDOMIZERS.search().
    """

    class Base:
        pass

    class Child(Base):
        pass

    SUBCLASSES_RANDOMIZERS[Base] = lambda: "OK"
    assert randomize(Child) == "OK"


def test_randomize_not_found_raises():
    """
    Pokud randomizér není nalezen → raise_randomizer_not_found.
    """
    with pytest.raises(Exception):
        randomize(str)


def test_randomize_passes_kwargs_to_randomizer():
    """
    randomize() musí předat kwargs přímo randomizéru.
    """
    GLOBAL_RANDOMIZERS[int] = lambda *, x: x + 10
    assert randomize(int, x=5) == 15


def test_randomize_value_type_name_injected():
    """
    Pokud randomizér má atribut _value_type_name → randomize() doplní typ do kwargs.
    """

    @value_type_name("dict_type")
    def fake_randomizer(*, dict_type):
        return dict_type

    GLOBAL_RANDOMIZERS[dict] = fake_randomizer

    result = randomize(dict)
    assert result is dict  # randomizér dostal dict_type=dict


def test_randomize_value_type_name_does_not_override_existing_kwarg():
    """
    Pokud už kwargs obsahuje parametr, dekorátor ho nesmí přepsat.
    """

    @value_type_name("t")
    def fake_randomizer(*, t):
        return t

    GLOBAL_RANDOMIZERS[int] = fake_randomizer

    result = randomize(int, t="USER")
    assert result == "USER"


def test_randomize_randomizer_exception_wrapped():
    """
    Pokud randomizér vyhodí výjimku → randomize() ji musí zabalit do RandomizeError.
    """

    def bad_randomizer():
        raise ValueError("FAIL")

    GLOBAL_RANDOMIZERS[int] = bad_randomizer

    with pytest.raises(RandomizeError):
        randomize(int)

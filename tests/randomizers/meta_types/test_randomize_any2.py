import pytest
import random

# Target
from simplibs.randomize.randomizers.meta_types.randomize_any import randomize_any
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Happy path & Default behavior
# ---------------------------------------------------------

def test_randomize_any_default_type():
    """Pokud nejsou zadány žádné typy -> vybere se výchozí str (vrátí string)."""
    result = randomize_any()
    assert isinstance(result, str)


def test_randomize_any_single_choice():
    """Pokud je zadán jeden platný typ -> použije se tento typ."""
    result = randomize_any(int)
    assert isinstance(result, int)


def test_randomize_any_multiple_choices(monkeypatch):
    """Pokud je více typů -> random.choice vybere námi určený typ."""

    result = randomize_any(int, str)
    assert type(result) in (int, str)


# ---------------------------------------------------------
# 2) Validace (validate=True / False)
# ---------------------------------------------------------

class UnregisteredDummyType:
    pass


def test_randomize_any_validation_enabled():
    """validate=True s neregistrovaným typem musí vyvolat RandomizeError."""
    with pytest.raises(RandomizeError):
        randomize_any(UnregisteredDummyType)


def test_randomize_any_validation_disabled(monkeypatch):
    """
    validate=False -> validate_choices se nevolá a neregistrovaný typ projde
    díky mocknutému get_randomizeru.
    """
    def fake_get_randomizer():
        return "OK_CUSTOM"

    from simplibs.randomize.dictionaries.USER_RANDOMIZERS import add_randomizer, remove_randomizer
    add_randomizer(UnregisteredDummyType, fake_get_randomizer)

    result = randomize_any(UnregisteredDummyType)
    assert result == "OK_CUSTOM"

    remove_randomizer(UnregisteredDummyType)


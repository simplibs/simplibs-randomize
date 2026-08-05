import pytest
import random

# Target
from src.simplibs.randomize.randomizers.special.randomize_any import randomize_any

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
# 1) Happy path
# ---------------------------------------------------------

def test_randomize_any_default_type():
    """
    Pokud nejsou zadány žádné typy → použije se str.
    """
    GLOBAL_RANDOMIZERS[str] = lambda: "X"

    result = randomize_any()
    assert result == "X"


def test_randomize_any_single_choice():
    """
    Pokud je zadán jeden typ → vždy se použije tento typ.
    """
    GLOBAL_RANDOMIZERS[int] = lambda: 999

    result = randomize_any(int)
    assert result == 999


def test_randomize_any_multiple_choices():
    """
    Pokud je více typů → random.choice vybere jeden.
    """
    GLOBAL_RANDOMIZERS[int] = lambda: 111
    GLOBAL_RANDOMIZERS[str] = lambda: "AAA"

    # Mock random.choice → vždy vybere první typ
    original_choice = random.choice
    try:
        random.choice = lambda seq: seq[0]

        result = randomize_any(int, str)
        assert result == 111

    finally:
        random.choice = original_choice


# ---------------------------------------------------------
# 2) Validace
# ---------------------------------------------------------

def test_randomize_any_validation_enabled():
    """
    validate=True → validate_choices musí být zavoláno.
    Pokud typ není v registru → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_any(int, validate=True)


def test_randomize_any_validation_disabled():
    """
    validate=False → validate_choices se nevolá.
    Typy nemusí být v registru.
    """
    # get_randomizer bude mocknutý → nemusíme mít registry
    original_get_randomizer = get_randomizer

    try:
        def fake_randomizer(_type):
            return lambda: "OK"

        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = fake_randomizer

        result = randomize_any(int, str, validate=False)
        assert result == "OK"

    finally:
        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = original_get_randomizer


# ---------------------------------------------------------
# 3) Deterministické chování
# ---------------------------------------------------------

def test_randomize_any_random_behavior_is_consistent():
    """
    Mock random.choice + mock get_randomizer → deterministické chování.
    """
    original_choice = random.choice
    original_get_randomizer = get_randomizer

    try:
        # choice vždy vybere první typ
        random.choice = lambda seq: seq[0]

        # get_randomizer vrátí deterministický randomizér
        def fake_randomizer(_type):
            if _type is int:
                return lambda: 111
            if _type is str:
                return lambda: "AAA"
            return lambda: "X"

        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = fake_randomizer

        result = randomize_any(int, str)
        assert result == 111

    finally:
        random.choice = original_choice
        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = original_get_randomizer

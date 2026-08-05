import pytest

# Target
from src.simplibs.randomize.tools._helpers import process_item

# Dependencies used inside process_item
from src.simplibs.randomize.tools.extract_type_and_kwargs import extract_type_and_kwargs
from src.simplibs.randomize.get_randomizer import get_randomizer
from src.simplibs.randomize.randomize import randomize

# Kwargs (jen jako Mapping, nebudeme testovat její interní logiku)
from simplibs.exception.testing import Kwargs


def test_process_item_simple_type_randomize():
    """
    Pokud je item obyčejný typ → process_item musí zavolat randomize(value_type).
    """
    def fake_randomize(value_type, **kwargs):
        return f"RANDOMIZED:{value_type.__name__}"

    # monkeypatch
    original_randomize = randomize
    try:
        import src.simplibs.randomize.randomize as rnd_mod
        rnd_mod.randomize = fake_randomize

        result = process_item(int)
        assert result == "RANDOMIZED:int"

    finally:
        import src.simplibs.randomize.randomize as rnd_mod
        rnd_mod.randomize = original_randomize


def test_process_item_simple_type_get_randomizer():
    """
    Pokud get_randomizers=True → process_item musí vrátit randomizér.
    """
    def fake_get_randomizer(value_type):
        return lambda: f"GEN:{value_type.__name__}"

    original_get_randomizer = get_randomizer
    try:
        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = fake_get_randomizer

        result = process_item(int, get_randomizers=True)
        assert callable(result)
        assert result() == "GEN:int"

    finally:
        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = original_get_randomizer


def test_process_item_tuple_with_kwargs_randomize():
    """
    Pokud je item tuple (typ, kwargs) → process_item musí předat kwargs do randomize().
    """
    def fake_randomize(value_type, **kwargs):
        return kwargs

    original_randomize = randomize
    try:
        import src.simplibs.randomize.randomize as rnd_mod
        rnd_mod.randomize = fake_randomize

        result = process_item((str, {"min": 5, "max": 10}))
        assert result == {"min": 5, "max": 10}

    finally:
        import src.simplibs.randomize.randomize as rnd_mod
        rnd_mod.randomize = original_randomize


def test_process_item_tuple_with_kwargs_get_randomizer():
    """
    Pokud get_randomizers=True → kwargs se ignorují a vrací se randomizér.
    """
    def fake_get_randomizer(value_type):
        return lambda: f"GEN:{value_type.__name__}"

    original_get_randomizer = get_randomizer
    try:
        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = fake_get_randomizer

        result = process_item((str, {"min": 5}), get_randomizers=True)
        assert result() == "GEN:str"

    finally:
        import src.simplibs.randomize.get_randomizer as gr_mod
        gr_mod.get_randomizer = original_get_randomizer


def test_process_item_with_kwargs_object():
    """
    Pokud je item tuple (typ, Kwargs) → musí se chovat stejně jako dict.
    """
    kw = Kwargs(strict=True, mode="debug")

    def fake_randomize(value_type, **kwargs):
        return kwargs

    original_randomize = randomize
    try:
        import src.simplibs.randomize.randomize as rnd_mod
        rnd_mod.randomize = fake_randomize

        result = process_item((float, kw))
        assert result == {"strict": True, "mode": "debug"}

    finally:
        import src.simplibs.randomize.randomize as rnd_mod
        rnd_mod.randomize = original_randomize

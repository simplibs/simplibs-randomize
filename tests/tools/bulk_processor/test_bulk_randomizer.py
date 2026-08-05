import pytest

# Target
from src.simplibs.randomize.tools.bulk_randomizer import bulk_randomizer

# Dependencies used inside bulk_randomizer
from src.simplibs.randomize.tools._helpers import process_item


def test_bulk_randomizer_positional_single_item():
    """
    Jediná položka → vrací tuple o jednom prvku.
    """
    def fake_process(item, get_randomizers=False):
        return f"VAL:{item}"

    original_process = process_item
    try:
        import src.simplibs.randomize.tools._helpers as hmod
        hmod.process_item = fake_process

        result = bulk_randomizer(int)
        assert result == ("VAL:int",)

    finally:
        import src.simplibs.randomize.tools._helpers as hmod
        hmod.process_item = original_process


def test_bulk_randomizer_positional_multiple_items():
    """
    Více položek → vrací tuple výsledků.
    """
    def fake_process(item, get_randomizers=False):
        return f"VAL:{item}"

    original_process = process_item
    try:
        import src.simplibs.randomize.tools._helpers as hmod
        hmod.process_item = fake_process

        result = bulk_randomizer(int, str, float)
        assert result == ("VAL:int", "VAL:str", "VAL:float")

    finally:
        import src.simplibs.randomize.tools._helpers as hmod
        hmod.process_item = original_process


def test_bulk_randomizer_dict_variant():
    """
    Pokud je jediný argument dict → vrací dict se zachovanými klíči.
    """
    def fake_process(item, get_randomizers=False):
        return f"VAL:{item}"

    original_process = process_item
    try:
        import src.simplibs.randomize.tools._helpers as hmod
        hmod.process_item = fake_process

        result = bulk_randomizer({"a": int, "b": str})
        assert result == {
            "a": "VAL:int",
            "b": "VAL:str",
        }

    finally:
        import src.simplibs.randomize.tools._helpers as hmod
        hmod.process_item = original_process


def test_bulk_randomizer_dict_variant_with_kwargs():
    """
    Dict varianta musí správně předat tuple (typ, kwargs) do process_item.
    """
    def fake_process(item, get_randomizers=False):
        return item  # vrátíme přesně to, co dostaneme

    original_process = process_item
    try:
        import src.simplibs.randomize.tools._helpers as hmod
        hmod.process_item = fake_process

        result = bulk_randomizer({
            "x": (int, {"min": 1}),
            "y": (str, {"max": 5}),
        })

        assert result == {
            "x": (int, {"min": 1}),
            "y": (str, {"max": 5}),
        }

    finally:
        import src.simplibs.randomize.tools._helpers as hmod
        hmod.process_item = original_process


def test_bulk_randomizer_get_randomizers_forwarding():
    """
    get_randomizers=True musí být předáno do process_item.
    """
    def fake_process(item, get_randomizers=False):
        return f"{item}:{get_randomizers}"

    original_process = process_item
    try:
        import src.simplibs.randomize.tools._helpers as hmod
        hmod.process_item = fake_process

        result = bulk_randomizer(int, str, get_randomizers=True)
        assert result == ("int:True", "str:True")

    finally:
        import src.simplibs.randomize.tools._helpers as hmod
        hmod.process_item = original_process

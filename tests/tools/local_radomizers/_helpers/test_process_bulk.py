import pytest

# Target
from src.simplibs.randomize.tools.local_randomizers._helpers.process_bulk import (
    process_bulk
)

# Dependency used inside process_bulk
from src.simplibs.randomize.tools.local_randomizers._helpers._process_methods import (
    _process_methods
)


def test_process_bulk_positional_single_item():
    """
    Jediná položka → vrací tuple o jednom prvku.
    """
    def fake_process(item, method, pass_kwargs):
        return f"VAL:{item}"

    original_pm = _process_methods
    try:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = fake_process

        result = process_bulk((int,), lambda x: x)
        assert result == ("VAL:int",)

    finally:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = original_pm


def test_process_bulk_positional_multiple_items():
    """
    Více položek → vrací tuple výsledků.
    """
    def fake_process(item, method, pass_kwargs):
        return f"VAL:{item}"

    original_pm = _process_methods
    try:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = fake_process

        result = process_bulk((int, str, float), lambda x: x)
        assert result == ("VAL:int", "VAL:str", "VAL:float")

    finally:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = original_pm


def test_process_bulk_dict_variant():
    """
    Pokud je jediný argument dict → vrací dict se zachovanými klíči.
    """
    def fake_process(item, method, pass_kwargs):
        return f"VAL:{item}"

    original_pm = _process_methods
    try:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = fake_process

        result = process_bulk(({"a": int, "b": str},), lambda x: x)
        assert result == {
            "a": "VAL:int",
            "b": "VAL:str",
        }

    finally:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = original_pm


def test_process_bulk_dict_variant_with_kwargs():
    """
    Dict varianta musí správně předat tuple (typ, kwargs) do _process_methods.
    """
    def fake_process(item, method, pass_kwargs):
        return item  # vrátíme přesně to, co dostaneme

    original_pm = _process_methods
    try:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = fake_process

        result = process_bulk(({
            "x": (int, {"min": 1}),
            "y": (str, {"max": 5}),
        },), lambda x: x)

        assert result == {
            "x": (int, {"min": 1}),
            "y": (str, {"max": 5}),
        }

    finally:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = original_pm


def test_process_bulk_pass_kwargs_forwarding():
    """
    pass_kwargs=True musí být předáno do _process_methods.
    """
    def fake_process(item, method, pass_kwargs):
        return f"{item}:{pass_kwargs}"

    original_pm = _process_methods
    try:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = fake_process

        result = process_bulk((int, str), lambda x: x, pass_kwargs=True)
        assert result == ("int:True", "str:True")

    finally:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = original_pm


def test_process_bulk_pass_kwargs_false():
    """
    pass_kwargs=False musí být předáno do _process_methods.
    """
    def fake_process(item, method, pass_kwargs):
        return f"{item}:{pass_kwargs}"

    original_pm = _process_methods
    try:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = fake_process

        result = process_bulk((int, str), lambda x: x, pass_kwargs=False)
        assert result == ("int:False", "str:False")

    finally:
        import src.simplibs.randomize.tools.local_randomizers._helpers._process_methods as pm_mod
        pm_mod._process_methods = original_pm

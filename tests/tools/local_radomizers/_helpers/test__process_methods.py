import pytest

# Target
from simplibs.randomize.tools.local_randomizers._helpers._process_methods import (
    _process_methods
)

# Dependency
from simplibs.randomize.tools.bulk_processor._helpers import extract_type_and_kwargs

# Kwargs (jen jako Mapping)# Test tools
from simplibs.exception.testing import Kwargs


def test_process_methods_simple_type_pass_kwargs_false():
    """
    Pokud je item obyčejný typ a pass_kwargs=False → volá se method(value_type).
    """
    def fake_method(value_type):
        return f"TYPE:{value_type.__name__}"

    result = _process_methods(int, fake_method, pass_kwargs=False)
    assert result == "TYPE:int"


def test_process_methods_simple_type_pass_kwargs_true():
    """
    Pokud je item obyčejný typ a pass_kwargs=True → volá se method(value_type, **{}).
    """
    def fake_method(value_type, **kwargs):
        return (value_type, kwargs)

    result = _process_methods(str, fake_method, pass_kwargs=True)
    assert result == (str, {})


def test_process_methods_tuple_with_dict_pass_kwargs_true():
    """
    Pokud je item tuple (typ, dict) → kwargs se předají do method.
    """
    def fake_method(value_type, **kwargs):
        return (value_type, kwargs)

    result = _process_methods((float, {"min": 1, "max": 5}), fake_method, pass_kwargs=True)
    assert result == (float, {"min": 1, "max": 5})


def test_process_methods_tuple_with_dict_pass_kwargs_false():
    """
    Pokud pass_kwargs=False → kwargs se ignorují.
    """
    def fake_method(value_type):
        return f"TYPE:{value_type.__name__}"

    result = _process_methods((float, {"min": 1}), fake_method, pass_kwargs=False)
    assert result == "TYPE:float"


def test_process_methods_tuple_with_kwargs_object():
    """
    Pokud je item tuple (typ, Kwargs) → musí se chovat stejně jako dict.
    """
    kw = Kwargs(strict=True, mode="debug")

    def fake_method(value_type, **kwargs):
        return (value_type, kwargs)

    result = _process_methods((str, kw), fake_method, pass_kwargs=True)
    assert result == (str, {"strict": True, "mode": "debug"})


def test_process_methods_invalid_kwargs_keys():
    """
    Pokud kwargs obsahuje ne‑string klíče → extract_type_and_kwargs vyhodí chybu.
    """
    with pytest.raises(Exception):
        _process_methods((int, {1: "bad"}), lambda x: x, pass_kwargs=True)

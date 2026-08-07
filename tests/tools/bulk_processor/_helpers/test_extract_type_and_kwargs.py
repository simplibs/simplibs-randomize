import pytest
from collections.abc import Mapping

# Target
from simplibs.randomize.tools.bulk_processor._helpers.extract_type_and_kwargs import extract_type_and_kwargs

# Kwargs (jen pro test, nebudeme testovat její interní logiku)# Test tools
from simplibs.exception.testing import Kwargs


def test_extract_type_and_kwargs_simple_type():
    """
    Pokud je item obyčejný typ → vrací (typ, {}).
    """
    value_type, kwargs = extract_type_and_kwargs(int)

    assert value_type is int
    assert kwargs == {}


def test_extract_type_and_kwargs_tuple_with_dict():
    """
    Pokud je item tuple (typ, dict) → vrací (typ, dict).
    """
    value_type, kwargs = extract_type_and_kwargs((str, {"min": 5, "max": 10}))

    assert value_type is str
    assert kwargs == {"min": 5, "max": 10}


def test_extract_type_and_kwargs_tuple_with_kwargs_object():
    """
    Pokud je item tuple (typ, Kwargs) → vrací (typ, Kwargs jako Mapping).
    """
    kw = Kwargs(strict=True, mode="debug")

    value_type, kwargs = extract_type_and_kwargs((float, kw))

    assert value_type is float
    assert isinstance(kwargs, Mapping)
    assert kwargs["strict"] is True
    assert kwargs["mode"] == "debug"


def test_extract_type_and_kwargs_invalid_keys():
    """
    Pokud kwargs obsahuje ne‑string klíče → validační chyba.
    """
    with pytest.raises(Exception):
        extract_type_and_kwargs((int, {1: "bad"}))


def test_extract_type_and_kwargs_tuple_wrong_second_element():
    """
    Pokud je tuple, ale druhý prvek není Mapping → bere se jako obyčejný typ.
    """
    value_type, kwargs = extract_type_and_kwargs((str, 123))

    assert value_type == (str, 123)
    assert kwargs == {}


def test_extract_type_and_kwargs_tuple_wrong_length():
    """
    Pokud tuple nemá délku 2 → bere se jako obyčejný typ.
    """
    value_type, kwargs = extract_type_and_kwargs((str, {"a": 1}, "extra"))

    assert value_type == (str, {"a": 1}, "extra")
    assert kwargs == {}

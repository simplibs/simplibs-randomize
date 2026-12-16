import pytest
from collections.abc import Mapping
from simplibs.randomize.tools._bulk_helpers._extract_type_and_kwargs import _extract_type_and_kwargs
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


class DummyKwargsMapping(Mapping):
    """Custom mapping to simulate semantic Kwargs wrapper objects inheriting from collections.abc.Mapping."""

    def __init__(self, data: dict):
        self._data = data

    def __getitem__(self, key):
        return self._data[key]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)


def test_extract_standalone_type() -> None:
    item = int
    value_type, kwargs = _extract_type_and_kwargs(item)

    assert value_type is int
    assert kwargs == {}


def test_extract_tuple_with_dict() -> None:
    item = (str, {"min_length": 5, "max_length": 10})
    value_type, kwargs = _extract_type_and_kwargs(item)

    assert value_type is str
    assert kwargs == {"min_length": 5, "max_length": 10}


def test_extract_tuple_with_mapping_wrapper() -> None:
    mapping_obj = DummyKwargsMapping({"val": 123})
    item = (float, mapping_obj)
    value_type, kwargs = _extract_type_and_kwargs(item)

    assert value_type is float
    assert kwargs is mapping_obj
    assert kwargs["val"] == 123


def test_extract_invalid_non_string_kwargs_keys_raises_error() -> None:
    # Invalid tuple where a keyword argument key is an integer instead of a string
    item = (int, {123: "invalid_key_type"})

    with pytest.raises(RandomizeError) as exc_info:
        _extract_type_and_kwargs(item)

    assert isinstance(exc_info.value, RandomizeError)


def test_extract_tuple_not_matching_kwargs_format_falls_back() -> None:
    # A tuple with 3 elements, or 2 elements where the second is NOT a mapping
    item = (int, str, float)
    value_type, kwargs = _extract_type_and_kwargs(item)

    assert value_type == (int, str, float)
    assert kwargs == {}
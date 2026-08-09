import pytest
from typing import Union, Any
from types import UnionType
from simplibs.randomize.randomizers.type_aware.structural.randomize_union import randomize_union
from simplibs.randomize.registry import RANDOMIZERS
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def dummy_int_gen():
    return 100


def dummy_str_gen():
    return "union_str"


def test_randomize_union_success():
    """Verifies successful generation from a parameterized Union type hint."""

    class CustomInt:
        pass

    class CustomStr:
        pass

    try:
        RANDOMIZERS[CustomInt] = dummy_int_gen
        RANDOMIZERS[CustomStr] = dummy_str_gen

        union_hint = Union[CustomInt, CustomStr]
        result = randomize_union(union_hint)

        assert result in [100, "union_str"]

    finally:
        for t in (CustomInt, CustomStr):
            if t in RANDOMIZERS._user_randomizers:
                del RANDOMIZERS._user_randomizers[t]


def test_randomize_union_pipe_syntax():
    """Verifies support for Python 3.10+ pipe syntax (e.g., int | str)."""
    # Using built-in types that have default randomizers registered
    union_hint = int | str
    result = randomize_union(union_hint)

    assert isinstance(result, (int, str))


def test_randomize_union_none_probability_forced():
    """Verifies that none_probability=1.0 always returns None when NoneType is included."""
    union_hint = Union[int, None]
    result = randomize_union(union_hint, none_probability=1.0)

    assert result is None


def test_randomize_union_generic_fallback():
    """Verifies that providing unparameterized base UnionType, Union, or Any returns None safely."""
    assert randomize_union(UnionType) is None
    assert randomize_union(Union) is None  # type: ignore
    assert randomize_union(Any) is None  # type: ignore


def test_randomize_union_invalid_type_raises_error():
    """Verifies that non-union type hints raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_union(int)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_union_only_none_raises_error():
    """Verifies that a union consisting solely of None raises unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_union(Union[None])  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_union_invalid_probability_raises_error():
    """Verifies that out-of-range or non-float none_probability raises unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_union(int | str, none_probability=1.5)

    assert isinstance(exc_info.value, RandomizeError)
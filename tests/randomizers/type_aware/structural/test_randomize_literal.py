import pytest
from typing import Literal, Any
from simplibs.randomize.randomizers.type_aware.structural.randomize_literal import randomize_literal
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_literal_success():
    """Verifies successful selection of a value from a parameterized Literal hint."""
    lit_type = Literal["apple", "banana", "cherry"]
    result = randomize_literal(lit_type)

    assert result in ["apple", "banana", "cherry"]


def test_randomize_literal_single_value():
    """Verifies that a single-value Literal always returns that exact value."""
    lit_type = Literal["only_one"]
    result = randomize_literal(lit_type)

    assert result == "only_one"


def test_randomize_literal_mixed_types():
    """Verifies that mixed-type Literal choices are correctly supported."""
    lit_type = Literal["string_val", 42, True]
    result = randomize_literal(lit_type)

    assert result in ["string_val", 42, True]


def test_randomize_literal_generic_fallback():
    """Verifies that providing unparameterized base Literal or Any returns None safely."""
    assert randomize_literal(Literal) is None
    assert randomize_literal(Any) is None  # type: ignore


def test_randomize_literal_invalid_type_raises_error():
    """Verifies that non-literal type hints raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_literal(str)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_literal_empty_raises_error():
    """Verifies that an empty Literal raises unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_literal(Literal[()])  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)
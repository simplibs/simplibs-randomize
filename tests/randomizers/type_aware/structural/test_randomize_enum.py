import pytest
from typing import Any
from enum import Enum, EnumType
from simplibs.randomize.randomizers.type_aware.structural.randomize_enum import randomize_enum
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


class SampleColor(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


def test_randomize_enum_success():
    """Verifies successful selection of a random member from a concrete Enum class."""
    result = randomize_enum(SampleColor)
    assert isinstance(result, SampleColor)
    assert result in SampleColor


def test_randomize_enum_with_exclusion():
    """Verifies that specified members are successfully excluded from selection."""
    # Exclude RED and GREEN, leaving only BLUE
    result = randomize_enum(SampleColor, exclude=[SampleColor.RED, SampleColor.GREEN])
    assert result == SampleColor.BLUE


def test_randomize_enum_generic_fallback():
    """Verifies that providing unparameterized base Enum types returns None safely."""
    assert randomize_enum(Enum) is None
    assert randomize_enum(EnumType) is None
    assert randomize_enum(Any) is None  # type: ignore


def test_randomize_enum_invalid_class_raises_error():
    """Verifies that non-enum classes or invalid types raise unified RandomizeError."""

    class NotAnEnum:
        RED = 1

    with pytest.raises(RandomizeError) as exc_info:
        randomize_enum(NotAnEnum)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_enum_exclude_all_raises_error():
    """Verifies that excluding all members of the enum raises unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_enum(SampleColor, exclude=[SampleColor.RED, SampleColor.GREEN, SampleColor.BLUE])

    assert isinstance(exc_info.value, RandomizeError)
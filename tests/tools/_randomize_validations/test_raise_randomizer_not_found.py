import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import assert_exception_function
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.registry.raise_randomizer_not_found import raise_randomizer_not_found
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Helper type for testing
class CustomTargetType:
    pass


# ---------------------------------------------------------
# Test for negative path (global lookup)
# ---------------------------------------------------------

def test_raise_randomizer_not_found_global(subtests) -> None:
    """Test that raise_randomizer_not_found raises RandomizeError with global lookup context."""

    type_name = getattr(CustomTargetType, "__name__", str(CustomTargetType))

    assert_exception_function(
        subtests,
        raise_randomizer_not_found,

        invalid_params=(CustomTargetType,),
        exception_type=RandomizeError,

        error_name="RANDOMIZER_NOT_FOUND",
        exception=KeyError,
        label="value_type",
        value=CustomTargetType,
        problem=(
            f"No registered randomizer found for '{type_name}'.",
            "The system cannot generate values for this type.",
        ),
        expected="A built-in supported type or a custom registered generator.",
        context=(
            f"Target type: {type_name}",
            f"Type representation: {CustomTargetType!r}",
            "Lookup scope: GLOBAL_RANDOMIZERS, SUBCLASSES_RANDOMIZERS, USER_RANDOMIZERS",
        ),
        how_to_fix=(
            f"Register a custom randomizer for '{type_name}':",
            "USER_RANDOMIZERS.add(CustomTargetType, my_generator_func)",
            "Or verify that the target type was specified correctly.",
        ),

        verbose=False
    )


# ---------------------------------------------------------
# Test for negative path (local lookup)
# ---------------------------------------------------------

def test_raise_randomizer_not_found_local(subtests) -> None:
    """Test that raise_randomizer_not_found raises RandomizeError with local lookup context."""

    type_name = getattr(CustomTargetType, "__name__", str(CustomTargetType))

    assert_exception_function(
        subtests,
        raise_randomizer_not_found,

        invalid_params=(CustomTargetType,),
        invalid_kwargs={"local": True},
        exception_type=RandomizeError,

        error_name="RANDOMIZER_NOT_FOUND",
        exception=KeyError,
        label="value_type",
        value=CustomTargetType,
        problem=(
            f"No registered randomizer found for '{type_name}'.",
            "The system cannot generate values for this type.",
        ),
        expected="A built-in supported type or a custom registered generator.",
        context=(
            f"Target type: {type_name}",
            f"Type representation: {CustomTargetType!r}",
            "Lookup scope: LOCAL_RANDOMIZERS GLOBAL_RANDOMIZERS, SUBCLASSES_RANDOMIZERS, USER_RANDOMIZERS",
        ),
        how_to_fix=(
            f"Register a custom randomizer for '{type_name}':",
            "local_randomizer.add(CustomTargetType, my_generator_func)",
            "Or verify that the target type was specified correctly.",
        ),

        verbose=False
    )
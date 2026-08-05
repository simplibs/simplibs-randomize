import pytest

# Target
from src.simplibs.randomize.exceptions._validations.not_found import (
    raise_randomizer_not_found
)

# Exception type
from src.simplibs.randomize.exceptions import RandomizeError

# SimpleException functional testing tool
from simplibs.exception.testing import assert_exception_function


# ---------------------------------------------------------
# 1) GLOBAL lookup varianta (local=False)
# ---------------------------------------------------------

def test_raise_randomizer_not_found_global(subtests):
    """Comprehensive functional audit of the structured RandomizeError (global lookup)."""

    value_type = int
    type_name = getattr(value_type, "__name__", str(value_type))

    assert_exception_function(
        subtests,
        raise_randomizer_not_found,
        exception_type=RandomizeError,
        invalid_params=(value_type,),   # local=False je default
        # Telemetry fields:
        error_name="RANDOMIZER_NOT_FOUND",
        label="value_type",
        value=value_type,
        problem=(
            f"No registered randomizer found for '{type_name}'.",
            "The system cannot generate values for this type.",
        ),
        expected="A built-in supported type or a custom registered generator.",
        context=(
            f"Target type: {type_name}",
            f"Type representation: {value_type!r}",
            "Lookup scope: GLOBAL_RANDOMIZERS, SUBCLASSES_RANDOMIZERS, USER_RANDOMIZERS",
        ),
        how_to_fix=(
            f"Register a custom randomizer for '{type_name}':",
            "USER_RANDOMIZERS.add(int, my_generator_func)",
            "Or verify that the target type was specified correctly.",
        ),
        exception=KeyError,
        verbose=False,
        deep_check=True,
    )


# ---------------------------------------------------------
# 2) LOCAL lookup varianta (local=True)
# ---------------------------------------------------------

def test_raise_randomizer_not_found_local(subtests):
    """Comprehensive functional audit of the structured RandomizeError (local lookup)."""

    value_type = str
    type_name = getattr(value_type, "__name__", str(value_type))

    assert_exception_function(
        subtests,
        raise_randomizer_not_found,
        exception_type=RandomizeError,
        invalid_params=(value_type,),   # local=True se předává jako kwarg
        # Telemetry fields:
        error_name="RANDOMIZER_NOT_FOUND",
        label="value_type",
        value=value_type,
        problem=(
            f"No registered randomizer found for '{type_name}'.",
            "The system cannot generate values for this type.",
        ),
        expected="A built-in supported type or a custom registered generator.",
        context=(
            f"Target type: {type_name}",
            f"Type representation: {value_type!r}",
            "Lookup scope: LOCAL_RANDOMIZERS GLOBAL_RANDOMIZERS, SUBCLASSES_RANDOMIZERS, USER_RANDOMIZERS",
        ),
        how_to_fix=(
            f"Register a custom randomizer for '{type_name}':",
            "local_randomizer.add(str, my_generator_func)",
            "Or verify that the target type was specified correctly.",
        ),
        exception=KeyError,
        verbose=False,
        deep_check=True,
        # local=True → musí být předáno jako keyword argument
        intro="",  # jen aby byl test čistý
        startswith=False,
        exact_match=False,
        local=True,
    )

import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.meta_types._validations import validate_choices
# Exception & Globals:
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.dictionaries import GLOBAL_RANDOMIZERS


# Helper to temporarily register/unregister types for testing if needed,
# or we can use existing types present/absent in GLOBAL_RANDOMIZERS.
# Assuming `int` and `str` are likely registered, and some dummy type is not.
class UnregisteredDummyType:
    pass


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "choices",
    [
        (),
        (int, str),
        (int,),
    ],
)
def test_valid_values(subtests, choices) -> None:
    """Test happy path when choices are empty or all registered in GLOBAL_RANDOMIZERS."""

    assert_function_valid_input(
        subtests,
        validate_choices,
        valid_params=(choices,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "choices, unknown_types",
    [
        ((UnregisteredDummyType,), (UnregisteredDummyType,)),
        ((int, UnregisteredDummyType), (UnregisteredDummyType,)),
    ],
)
def test_invalid_values(subtests, choices, unknown_types) -> None:
    """Test that unregistered choices raise RandomizeError."""

    # Ensure int is registered, but UnregisteredDummyType is not
    GLOBAL_RANDOMIZERS[int] = lambda: 0
    if UnregisteredDummyType in GLOBAL_RANDOMIZERS:
        del GLOBAL_RANDOMIZERS[UnregisteredDummyType]

    assert_exception_function(
        subtests,
        validate_choices,

        invalid_params=(choices,),
        exception_type=RandomizeError,

        error_name="UNSUPPORTED CHOICE TYPES",
        label="choices",
        value=unknown_types,
        problem=f"The following candidate types do not have registered randomizers in global scope: {unknown_types!r}.",
        expected="Registered types (built-in defaults, USER_RANDOMIZERS, or SUBCLASSES_RANDOMIZERS).",
        how_to_fix=(
            "If these are valid local types or custom instances, disable global validation by passing 'validate=False'.",
            "Example: randomize_any(MyLocalType, validate=False)",
            "Alternatively, register a randomizer globally via USER_RANDOMIZERS.add(MyLocalType, my_randomizer).",
        ),
        context="Validation of candidate types against GLOBAL_RANDOMIZERS in randomize_any().",
        exception=TypeError,

        verbose=False
    )
import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file & helpers
from simplibs.randomize.randomizers._common_validations import (
    validate_max_length_is_int
)
from simplibs.randomize.randomizers._common_validations._get_value_type_example import (
    _get_value_type_example
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "max_length, type_name",
    [
        (0, "dict"),
        (5, "list"),
        (10, "set"),
        (100, "tuple"),
        (5, "unknown_func"),
    ],
)
def test_valid_values(subtests, max_length, type_name) -> None:
    """Test happy path when max_length is an integer."""

    assert_function_valid_input(
        subtests,
        validate_max_length_is_int,
        valid_params=(max_length, type_name),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "max_length, type_name",
    [
        (5.0, "dict"),
        ("5", "list"),
        (None, "set"),
        (True, "tuple"),
        (5.5, "unknown_func"),
    ],
)
def test_invalid_values(subtests, max_length, type_name) -> None:
    """Test that non-integer max_length raises RandomizeError."""

    # Dynamické sestavení hodnot přesně tak, jak to dělá testovaná funkce
    func_name = f"randomize_{type_name}"
    value_type_example = _get_value_type_example(type_name)
    param_example = "max_length=5"

    assert_exception_function(
        subtests,
        validate_max_length_is_int,

        invalid_params=(max_length, type_name),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="max_length",
        value=max_length,
        problem=f"Expected an int, but received {type(max_length).__name__}.",
        expected=f"A non-negative integer representing maximum {type_name} length.",
        how_to_fix=(
            "Ensure you pass an integer value for max_length.",
            f"Example: {func_name}({value_type_example}{param_example})",
        ),
        context=f"Validation of 'max_length' parameter type in {func_name}().",
        exception=TypeError,

        verbose=False
    )
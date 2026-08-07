import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.union import (
    validate_none_probability_is_float
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "none_probability",
    [
        0.0,
        0.5,
        1.0,
        0.123,
    ],
)
def test_valid_values(subtests, none_probability) -> None:
    """Test happy path when none_probability is a float."""

    assert_function_valid_input(
        subtests,
        validate_none_probability_is_float,
        valid_params=(none_probability,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "none_probability",
    [
        0,
        1,
        "0.5",
        None,
        True,
    ],
)
def test_invalid_values(subtests, none_probability) -> None:
    """Test that non-float none_probability raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_none_probability_is_float,

        invalid_params=(none_probability,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="none_probability",
        value=none_probability,
        problem=f"Expected a float, but received {type(none_probability).__name__}.",
        expected="A float between 0.0 and 1.0.",
        how_to_fix=(
            "Ensure you pass a float value for none_probability.",
            "Example: randomize_union(int | None, none_probability=0.3)",
        ),
        context="Validation of none_probability type in randomize_union().",
        exception=TypeError,

        verbose=False
    )
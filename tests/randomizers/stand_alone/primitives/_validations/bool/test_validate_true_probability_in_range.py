import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.bool import (
    validate_true_probability_in_range
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_value",
    [
        0.0,
        0.5,
        1.0,
        0.0001,
        0.9999,
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for valid probability values within [0.0, 1.0]."""

    assert_function_valid_input(
        subtests,
        validate_true_probability_in_range,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        -0.1,
        1.1,
        -1.0,
        2.0,
        100.0,
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that invalid probability values outside [0.0, 1.0] raise RandomizeError."""
    assert_exception_function(
        subtests,
        validate_true_probability_in_range,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="PARAMETER OUT OF BOUNDS",
        label="true_probability",
        value=invalid_value,
        problem=f"Probability value {invalid_value} is outside the allowed range [0.0, 1.0].",
        expected="A float value in the range 0.0 <= true_probability <= 1.0.",
        how_to_fix=(
            "Provide a probability float between 0.0 (never True) and 1.0 (always True).",
            "If you are passing percentages (e.g., 50), divide by 100.0 first (e.g., 0.5).",
        ),
        context="Validation of 'true_probability' parameter boundaries in randomize_bool().",
        exception=ValueError,

        verbose=False
    )
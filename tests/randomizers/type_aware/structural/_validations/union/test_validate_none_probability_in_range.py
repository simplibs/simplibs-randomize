import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.union import (
    validate_none_probability_in_range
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
    """Test happy path when none_probability is between 0.0 and 1.0."""

    assert_function_valid_input(
        subtests,
        validate_none_probability_in_range,
        valid_params=(none_probability,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "none_probability",
    [
        -0.1,
        -1.0,
        1.1,
        2.0,
    ],
)
def test_invalid_values(subtests, none_probability) -> None:
    """Test that out-of-bounds none_probability raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_none_probability_in_range,

        invalid_params=(none_probability,),
        exception_type=RandomizeError,

        error_name="PARAMETER OUT OF BOUNDS",
        label="none_probability",
        value=none_probability,
        problem="The none_probability value is outside the range 0.0–1.0.",
        expected="A float between 0.0 and 1.0.",
        how_to_fix=(
            "Provide a none_probability value within the valid range.",
        ),
        context="Validation of none_probability bounds in randomize_union().",
        exception=ValueError,

        verbose=False
    )
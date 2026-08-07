import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.enum import (
    validate_exclude_is_iterable_or_none
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "exclude",
    [
        None,
        [],
        [1, 2, 3],
        (1, 2),
        {1, 2},
        "abc",
    ],
)
def test_valid_values(subtests, exclude) -> None:
    """Test happy path when exclude is None or an iterable."""

    assert_function_valid_input(
        subtests,
        validate_exclude_is_iterable_or_none,
        valid_params=(exclude,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "exclude",
    [
        123,
        12.34,
        True,
        object(),
    ],
)
def test_invalid_values(subtests, exclude) -> None:
    """Test that non-iterable and non-None exclude raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_exclude_is_iterable_or_none,

        invalid_params=(exclude,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="exclude",
        value=exclude,
        problem="The exclude parameter is not None and not an iterable.",
        expected="None or an iterable of Enum members.",
        how_to_fix=(
            "Pass None or an iterable such as a list or tuple.",
            "Example: randomize_enum(Color, exclude=[Color.RED])",
        ),
        context="Validation of exclude parameter type in randomize_enum().",
        exception=TypeError,

        verbose=False
    )
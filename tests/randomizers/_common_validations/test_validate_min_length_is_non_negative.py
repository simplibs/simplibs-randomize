import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file & helpers
from simplibs.randomize.randomizers._common_validations import (
    validate_min_length_is_non_negative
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
    "min_length, type_name",
    [
        (0, "dict"),
        (1, "list"),
        (5, "set"),
        (10, "tuple"),
        (0, "unknown_func"),
    ],
)
def test_valid_values(subtests, min_length, type_name) -> None:
    """Test happy path when min_length is non-negative."""

    assert_function_valid_input(
        subtests,
        validate_min_length_is_non_negative,
        valid_params=(min_length, type_name),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_length, type_name",
    [
        (-1, "dict"),
        (-5, "list"),
        (-10, "set"),
        (-100, "tuple"),
        (-1, "unknown_func"),
    ],
)
def test_invalid_values(subtests, min_length, type_name) -> None:
    """Test that negative min_length raises RandomizeError."""

    # Dynamické sestavení hodnot přesně tak, jak to dělá testovaná funkce
    func_name = f"randomize_{type_name}"
    value_type_example = _get_value_type_example(type_name)
    param_example = "min_length=0"

    assert_exception_function(
        subtests,
        validate_min_length_is_non_negative,

        invalid_params=(min_length, type_name),
        exception_type=RandomizeError,

        error_name="PARAMETER OUT OF BOUNDS",
        label="min_length",
        value=min_length,
        problem=f"The {type_name} min_length value cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a min_length value that is 0 or greater.",
            f"Example: {func_name}({value_type_example}{param_example})",
        ),
        context=f"Validation of 'min_length' parameter bounds in {func_name}().",
        exception=ValueError,

        verbose=False
    )
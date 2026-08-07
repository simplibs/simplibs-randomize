import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file & helpers
from simplibs.randomize.randomizers._common_validations import (
    validate_min_length_le_max_length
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
    "min_length, max_length, type_name",
    [
        (0, 0, "dict"),
        (1, 5, "list"),
        (5, 5, "set"),
        (2, 10, "tuple"),
        (1, 3, "unknown_func"),
    ],
)
def test_valid_values(subtests, min_length, max_length, type_name) -> None:
    """Test happy path when min_length is less than or equal to max_length."""

    assert_function_valid_input(
        subtests,
        validate_min_length_le_max_length,
        valid_params=(min_length, max_length, type_name),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_length, max_length, type_name",
    [
        (6, 5, "dict"),
        (2, 1, "list"),
        (10, 0, "set"),
        (5, 4, "tuple"),
        (3, 2, "unknown_func"),
    ],
)
def test_invalid_values(subtests, min_length, max_length, type_name) -> None:
    """Test that min_length greater than max_length raises RandomizeError."""

    # Dynamické sestavení hodnot přesně tak, jak to dělá testovaná funkce
    func_name = f"randomize_{type_name}"
    value_type_example = _get_value_type_example(type_name)
    param_example = "min_length=1, max_length=5"

    assert_exception_function(
        subtests,
        validate_min_length_le_max_length,

        invalid_params=(min_length, max_length, type_name),
        exception_type=RandomizeError,

        error_name="INVALID RANGE",
        label="min_length vs max_length",
        value=(min_length, max_length),
        problem=f"min_length ({min_length}) is greater than max_length ({max_length}).",
        expected="min_length must be less than or equal to max_length.",
        how_to_fix=(
            "Ensure min_length <= max_length.",
            f"Example: {func_name}({value_type_example}{param_example})",
        ),
        context=f"Validation of length range in {func_name}().",
        exception=ValueError,

        verbose=False
    )
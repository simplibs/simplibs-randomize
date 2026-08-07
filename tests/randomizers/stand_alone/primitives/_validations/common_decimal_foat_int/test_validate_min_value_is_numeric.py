import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.common_decimal_foat_int.validate_min_value_is_numeric import (
    validate_min_value_is_numeric
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_value, type_name",
    [
        (0.0, "decimal"),
        (0, "decimal"),
        (10.5, "float"),
        (100, "float"),
    ],
)
def test_valid_values(subtests, min_value, type_name) -> None:
    """Test happy path when min_value is a float or int."""

    assert_function_valid_input(
        subtests,
        validate_min_value_is_numeric,
        valid_params=(min_value, type_name),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_value, type_name",
    [
        ("0.0", "decimal"),
        (None, "decimal"),
        ("10", "float"),
        (False, "float"),
    ],
)
def test_invalid_values(subtests, min_value, type_name) -> None:
    """Test that non-numeric min_value raises RandomizeError."""

    func_name = f"randomize_{type_name}"

    assert_exception_function(
        subtests,
        validate_min_value_is_numeric,

        invalid_params=(min_value, type_name),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="min_value",
        value=min_value,
        problem=f"Expected float or int, but received {type(min_value).__name__}.",
        expected="A numeric value (float or int) for min_value.",
        how_to_fix=(
            "Ensure you pass a float or integer for min_value.",
            f"Example: {func_name}(min_value=0.0)",
        ),
        context=f"Validation of 'min_value' parameter type in {func_name}().",
        exception=TypeError,

        verbose=False
    )
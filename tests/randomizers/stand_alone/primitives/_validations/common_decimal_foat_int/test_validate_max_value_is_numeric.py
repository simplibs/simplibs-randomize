import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.common_decimal_foat_int.validate_max_value_is_numeric import (
    validate_max_value_is_numeric
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "max_value, type_name",
    [
        (1000.0, "decimal"),
        (1000, "decimal"),
        (500.5, "float"),
        (100, "float"),
    ],
)
def test_valid_values(subtests, max_value, type_name) -> None:
    """Test happy path when max_value is a float or int."""

    assert_function_valid_input(
        subtests,
        validate_max_value_is_numeric,
        valid_params=(max_value, type_name),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "max_value, type_name",
    [
        ("1000.0", "decimal"),
        (None, "decimal"),
        ("500", "float"),
        (True, "float"),
    ],
)
def test_invalid_values(subtests, max_value, type_name) -> None:
    """Test that non-numeric max_value raises RandomizeError."""

    func_name = f"randomize_{type_name}"

    assert_exception_function(
        subtests,
        validate_max_value_is_numeric,

        invalid_params=(max_value, type_name),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="max_value",
        value=max_value,
        problem=f"Expected float or int, but received {type(max_value).__name__}.",
        expected="A numeric value (float or int) for max_value.",
        how_to_fix=(
            "Ensure you pass a float or integer for max_value.",
            f"Example: {func_name}(max_value=1000.0)",
        ),
        context=f"Validation of 'max_value' parameter type in {func_name}().",
        exception=TypeError,

        verbose=False
    )
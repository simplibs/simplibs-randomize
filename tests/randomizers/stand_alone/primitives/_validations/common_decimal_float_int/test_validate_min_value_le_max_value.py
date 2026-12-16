from typing import Any
import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.common_decimal_float_int.validate_min_value_le_max_value import (
    validate_min_value_le_max_value
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_value, max_value, type_name",
    [
        (0.0, 1000.0, "decimal"),
        (0.0, 1000.0, "float"),
        (0, 1000, "int"),
        (5.0, 5.0, "float"),
        (10, 10, "int"),
    ],
)
def test_valid_values(subtests: Any, min_value: Any, max_value: Any, type_name: Any) -> None:
    assert_function_valid_input(
        subtests,
        validate_min_value_le_max_value,
        valid_params=(min_value, max_value, type_name),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_value, max_value, type_name, expected_params",
    [
        (1500.0, 1000.0, "decimal", "min_value=0.0, max_value=100.0"),
        (2000.0, 500.0, "float", "min_value=0.0, max_value=100.0"),
        (1500, 1000, "int", "min_value=0, max_value=100"),
    ],
)
def test_invalid_values(subtests: Any, min_value: Any, max_value: Any, type_name: Any, expected_params: Any) -> None:
    func_name = f"randomize_{type_name}"

    assert_exception_function(
        subtests,
        validate_min_value_le_max_value,

        invalid_params=(min_value, max_value, type_name),
        exception_type=RandomizeError,

        error_name="RANDOMIZE_PARAM_RANGE_ERROR",
        label="min_value vs max_value",
        value=(min_value, max_value),
        problem=f"min_value ({min_value}) is greater than max_value ({max_value}).",
        expected="min_value must be less than or equal to max_value.",
        how_to_fix=(
            "Ensure min_value <= max_value.",
            f"Example: {func_name}({expected_params})",
        ),
        context=f"Validation of boundaries in {func_name}().",
        exception=ValueError,

        verbose=False
    )
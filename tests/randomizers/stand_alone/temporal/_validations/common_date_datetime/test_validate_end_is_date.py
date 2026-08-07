import pytest
from datetime import date, datetime
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.temporal._validations.common_date_datetime.validate_end_is_date import (
    validate_end_is_date
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "end, type_name",
    [
        (date(2025, 12, 31), "date"),
        (datetime(2025, 12, 31, 23, 59, 59), "datetime"),
    ],
)
def test_valid_values(subtests, end, type_name) -> None:
    """Test happy path when end is a valid date/datetime instance."""

    assert_function_valid_input(
        subtests,
        validate_end_is_date,
        valid_params=(end, type_name),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "end, type_name",
    [
        ("2025-12-31", "date"),
        (None, "date"),
        ("2025-12-31 23:59:59", "datetime"),
        (1717171717, "datetime"),
    ],
)
def test_invalid_values(subtests, end, type_name) -> None:
    """Test that invalid end type raises RandomizeError."""

    func_name = f"randomize_{type_name}"

    assert_exception_function(
        subtests,
        validate_end_is_date,

        invalid_params=(end, type_name),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="end",
        value=end,
        problem=f"Expected a {type_name} instance, but received {type(end).__name__}.",
        expected=f"A datetime.{type_name} instance.",
        how_to_fix=(
            f"Ensure you pass a {type_name} object for end.",
            f"Example: {func_name}(end={type_name}(2025, 12, 31))",
        ),
        context=f"Validation of 'end' parameter type in {func_name}().",
        exception=TypeError,

        verbose=False
    )
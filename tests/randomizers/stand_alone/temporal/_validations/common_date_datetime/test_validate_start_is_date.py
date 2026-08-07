import pytest
from datetime import date, datetime
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.temporal._validations.common_date_datetime.validate_start_is_date import (
    validate_start_is_date
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "start, type_name",
    [
        (date(2020, 1, 1), "date"),
        (datetime(2020, 1, 1, 0, 0, 0), "datetime"),
    ],
)
def test_valid_values(subtests, start, type_name) -> None:
    """Test happy path when start is a valid date/datetime instance."""

    assert_function_valid_input(
        subtests,
        validate_start_is_date,
        valid_params=(start, type_name),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "start, type_name",
    [
        ("2020-01-01", "date"),
        (None, "date"),
        ("2020-01-01 00:00:00", "datetime"),
        (0, "datetime"),
    ],
)
def test_invalid_values(subtests, start, type_name) -> None:
    """Test that invalid start type raises RandomizeError."""

    func_name = f"randomize_{type_name}"

    assert_exception_function(
        subtests,
        validate_start_is_date,

        invalid_params=(start, type_name),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="start",
        value=start,
        problem=f"Expected a {type_name} instance, but received {type(start).__name__}.",
        expected=f"A datetime.{type_name} instance.",
        how_to_fix=(
            f"Ensure you pass a {type_name} object for start.",
            f"Example: {func_name}(start={type_name}(2020, 1, 1))",
        ),
        context=f"Validation of 'start' parameter type in {func_name}().",
        exception=TypeError,

        verbose=False
    )
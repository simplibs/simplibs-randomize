import pytest
from datetime import date, datetime
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.temporal._validations.common_date_datetime.validate_start_le_end import (
    validate_start_le_end
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "start, end, type_name",
    [
        (date(2020, 1, 1), date(2025, 12, 31), "date"),
        (date(2025, 12, 31), date(2025, 12, 31), "date"),
        (datetime(2020, 1, 1, 0, 0), datetime(2025, 12, 31, 23, 59), "datetime"),
        (datetime(2024, 6, 1, 12, 0), datetime(2024, 6, 1, 12, 0), "datetime"),
    ],
)
def test_valid_values(subtests, start, end, type_name) -> None:
    """Test happy path when start is less than or equal to end."""

    assert_function_valid_input(
        subtests,
        validate_start_le_end,
        valid_params=(start, end, type_name),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "start, end, type_name",
    [
        (date(2026, 1, 1), date(2020, 1, 1), "date"),
        (datetime(2026, 1, 1, 10, 0), datetime(2020, 1, 1, 10, 0), "datetime"),
    ],
)
def test_invalid_values(subtests, start, end, type_name) -> None:
    """Test that start after end raises RandomizeError."""

    func_name = f"randomize_{type_name}"

    assert_exception_function(
        subtests,
        validate_start_le_end,

        invalid_params=(start, end, type_name),
        exception_type=RandomizeError,

        error_name="INVALID RANGE",
        label="start vs end",
        value=(start, end),
        problem=f"start {type_name} ({start}) is after end {type_name} ({end}).",
        expected=f"start {type_name} must be less than or equal to end {type_name}.",
        how_to_fix=(
            "Ensure start <= end.",
            f"Example: {func_name}(start={type_name}(2020, 1, 1), end={type_name}(2025, 12, 31))",
        ),
        context=f"Validation of {type_name} interval boundaries in {func_name}().",
        exception=ValueError,

        verbose=False
    )
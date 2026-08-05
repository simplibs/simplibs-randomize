from datetime import date
# Outers
from ......exceptions import RandomizeError


def validate_start_le_end(
    start: date,
    end: date
) -> None:
    """Validates that start date is less than or equal to end date."""

    if start <= end:
        return

    raise RandomizeError(
        error_name="INVALID RANGE",
        label="start vs end",
        value=(start, end),
        problem=f"start date ({start}) is after end date ({end}).",
        expected="start date must be less than or equal to end date.",
        how_to_fix=(
            "Ensure start <= end.",
            "Example: randomize_date(start=date(2020, 1, 1), end=date(2025, 12, 31))",
        ),
        context="Validation of date interval boundaries in randomize_date().",
        exception=ValueError,
    )
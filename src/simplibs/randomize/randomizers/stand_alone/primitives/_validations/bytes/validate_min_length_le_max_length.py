# Outers
from ......exceptions import RandomizeError


def validate_min_length_le_max_length(
    min_length: int,
    max_length: int
) -> None:
    """Validates that min_length is less than or equal to max_length."""

    if min_length <= max_length:
        return

    raise RandomizeError(
        error_name="INVALID RANGE",
        label="min_length vs max_length",
        value=(min_length, max_length),
        problem=f"min_length ({min_length}) is greater than max_length ({max_length}).",
        expected="min_length must be less than or equal to max_length.",
        how_to_fix=(
            "Ensure min_length <= max_length.",
            "Example: randomize_bytes(min_length=5, max_length=15)",
        ),
        context="Validation of length bounds interval in randomize_bytes().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_min_length_le_max_length Exception Helper

## Conceptual Overview
- Type: Conditional Interval Validation Utility.
- Purpose: Enforces that `min_length` does not exceed `max_length` (`min_length <= max_length`) in `randomize_bytes()`.
- Role in Architecture: Guards byte sequence generation against inverted boundary intervals.

## Execution Flow & Architecture

1. **Interval Check:** Verifies if `min_length <= max_length`. Returns silently if valid.
2. **Structured Raising:** If `min_length` is greater than `max_length`, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""
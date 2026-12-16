# Outers
from ......exceptions import RandomizeError


def validate_name_length_is_positive(
    name_length: int
) -> None:
    """Validates that name_length is greater than 0."""

    if name_length > 0:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="name_length",
        value=name_length,
        problem=f"The name_length value {name_length} must be greater than 0.",
        expected="An integer greater than 0.",
        how_to_fix=(
            "Provide a positive integer for name_length (e.g., 5, 10).",
        ),
        context="Validation of 'name_length' boundaries in randomize_path().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_name_length_is_positive Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility.
- Purpose: Enforces that `name_length` is strictly positive (`> 0`) in `randomize_path()`.
- Role in Architecture: Guards filename length boundaries against zero or negative values.

## Execution Flow & Architecture

1. **Range Check:** Verifies if `name_length > 0`. Returns silently if valid.
2. **Structured Raising:** If non-positive, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""
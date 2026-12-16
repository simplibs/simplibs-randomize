# Outers
from ......exceptions import RandomizeError


def validate_none_probability_in_range(
    none_probability: float
) -> None:
    """Validates that none_probability is between 0.0 and 1.0."""

    if 0.0 <= none_probability <= 1.0:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="none_probability",
        value=none_probability,
        problem="The none_probability value is outside the range 0.0–1.0.",
        expected="A float between 0.0 and 1.0.",
        how_to_fix=(
            "Provide a none_probability value within the valid range.",
        ),
        context="Validation of none_probability bounds in randomize_union().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_none_probability_in_range Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility.
- Purpose: Enforces that `none_probability` falls strictly within the interval `[0.0, 1.0]` in `randomize_union()`.
- Role in Architecture: Guards union generation configurations against out-of-bounds probability settings.

## Execution Flow & Architecture

1. **Range Check:** Uses `0.0 <= none_probability <= 1.0` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the probability is out of bounds, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""
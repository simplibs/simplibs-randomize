from typing import Any
from collections.abc import Iterable
# Outers
from ......exceptions import RandomizeError


def validate_exclude_is_iterable_or_none(
    exclude: Any
) -> None:
    """Validates that exclude is either None or an iterable."""

    if exclude is None or isinstance(exclude, Iterable):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="exclude",
        value=exclude,
        problem="The exclude parameter is not None and not an iterable.",
        expected="None or an iterable of Enum members.",
        how_to_fix=(
            "Pass None or an iterable such as a list or tuple.",
            "Example: randomize_enum(Color, exclude=[Color.RED])",
        ),
        context="Validation of exclude parameter type in randomize_enum().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_exclude_is_iterable_or_none Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that the `exclude` parameter is either `None` or an `Iterable` in `randomize_enum()`.
- Role in Architecture: Guards enum generation configurations against invalid non-iterable exclusion parameters.

## Execution Flow & Architecture

1. **Type & Presence Check:** Uses `exclude is None or isinstance(exclude, Iterable)` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the parameter is neither `None` nor an iterable, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""
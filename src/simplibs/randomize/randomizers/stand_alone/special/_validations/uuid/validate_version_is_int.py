from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_version_is_int(
    version: Any
) -> None:
    """Validates that version is an integer."""

    if type(version) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="version",
        value=version,
        problem=f"Expected an int, but received {type(version).__name__}.",
        expected="An integer representing the UUID version (e.g., 4).",
        how_to_fix=(
            "Ensure you pass an integer value for version.",
            "Example: randomize_uuid(version=4)",
        ),
        context="Validation of 'version' parameter type in randomize_uuid().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_version_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `version` is strictly a Python `int` type in `randomize_uuid()`.
- Role in Architecture: Guards UUID generation configurations against non-integer version inputs.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(version) is int` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""
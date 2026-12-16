from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_extension_is_str(
    extension: Any
) -> None:
    """Validates that extension is a string."""

    if type(extension) is str:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="extension",
        value=extension,
        problem=f"Expected str, but received {type(extension).__name__}.",
        expected="A string representing a file extension (e.g., '.txt').",
        how_to_fix=(
            "Ensure you pass a string for extension.",
            "Example: randomize_path(extension='.txt')",
        ),
        context="Validation of 'extension' parameter type in randomize_path().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_extension_is_str Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `extension` is strictly a Python `str` type in `randomize_path()`.
- Role in Architecture: Guards file path configurations against non-string file extensions.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(extension) is str` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""
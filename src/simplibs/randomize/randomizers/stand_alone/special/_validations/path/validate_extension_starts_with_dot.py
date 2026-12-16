# Outers
from ......exceptions import RandomizeError


def validate_extension_starts_with_dot(
    extension: str
) -> None:
    """Validates that extension starts with a dot ('.')."""

    if extension.startswith("."):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PATH_EXTENSION_ERROR",
        label="extension",
        value=extension,
        problem=f"Extension '{extension}' does not start with a dot ('.').",
        expected="A string starting with a dot, such as '.txt' or '.json'.",
        how_to_fix=(
            "Add a leading dot to your extension parameter.",
            f"Example: extension='.{extension}'",
        ),
        context="Validation of 'extension' format in randomize_path().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_extension_starts_with_dot Exception Helper

## Conceptual Overview
- Type: Conditional Format Validation Utility.
- Purpose: Enforces that `extension` starts with a dot (`'.'`) in `randomize_path()`.
- Role in Architecture: Guards file path composition against malformed extensions lacking a dot prefix.

## Execution Flow & Architecture

1. **Format Check:** Uses `extension.startswith(".")` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the format check fails, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""
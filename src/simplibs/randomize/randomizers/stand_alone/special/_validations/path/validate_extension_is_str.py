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
        error_name="INVALID PARAMETER TYPE",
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
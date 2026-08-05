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
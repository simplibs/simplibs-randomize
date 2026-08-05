# Outers
from ......exceptions import RandomizeError


def validate_extension_starts_with_dot(
    extension: str
) -> None:
    """Validates that extension starts with a dot ('.')."""

    if extension.startswith("."):
        return

    raise RandomizeError(
        error_name="INVALID EXTENSION FORMAT",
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
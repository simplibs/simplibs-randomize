from pathlib import Path
from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_directory_is_str_or_path(
    directory: Any
) -> None:
    """Validates that directory is a string or Path object."""

    if type(directory) is str or isinstance(directory, Path):
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="directory",
        value=directory,
        problem=f"Expected str or Path, but received {type(directory).__name__}.",
        expected="A valid directory path as a string or Path instance.",
        how_to_fix=(
            "Ensure you pass a string or Path instance for directory.",
            "Example: randomize_path(directory='/tmp')",
        ),
        context="Validation of 'directory' parameter type in randomize_path().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_directory_is_str_or_path Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `directory` is either a Python `str` or a `pathlib.Path` instance in `randomize_path()`.
- Role in Architecture: Guards path generation configurations against invalid directory container types.

## Execution Flow & Architecture

1. **Type Check:** Uses strict checks `type(directory) is str or isinstance(directory, Path)` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""
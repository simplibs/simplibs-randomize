from pathlib import Path
from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_directory_is_str_path_or_none(
    directory: Any
) -> None:
    """Validates that directory is a string, a Path object or None."""

    if directory is None or type(directory) is str or isinstance(directory, Path):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="directory",
        value=directory,
        problem=f"Expected str, Path or None, but received {type(directory).__name__}.",
        expected="A directory path as a string or Path instance, or None for the temporary directory of the system.",
        how_to_fix=(
            "Ensure you pass a string, a Path instance or None for directory.",
            "Example: randomize_path(directory='/var/log')",
        ),
        context="Validation of 'directory' parameter type in randomize_path().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_directory_is_str_path_or_none Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `directory` is a Python `str`, a `pathlib.Path` instance or `None` in `randomize_path()`.
- Role in Architecture: Guards path generation configurations against invalid directory container types.
  `None` is the default and means the temporary directory of the system (`tempfile.gettempdir()`).

## Execution Flow & Architecture

1. **Type Check:** Uses `directory is None or type(directory) is str or isinstance(directory, Path)`. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""

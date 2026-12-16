import random
import string
import tempfile
from pathlib import Path
# Inners
from ._validations.path import (
    validate_directory_is_str_path_or_none,
    validate_extension_is_str,
    validate_extension_starts_with_dot,
    validate_name_length_is_int,
    validate_name_length_is_positive,
)


def randomize_path(
    *,
    directory: str | Path | None = None,
    extension: str = ".txt",
    name_length: int = 10,
) -> Path:
    """
    Generates a random file path (the file does not need to exist).

    Args:
        directory: Directory where the path should reside.
            None means the temporary directory of the system (tempfile.gettempdir()),
            e.g. "/tmp" on Linux or the Temp folder of the user on Windows.
            Defaults to None.
        extension: File extension (including leading dot).
            Defaults to ".txt".
        name_length: Length of the randomly generated base filename.
            Defaults to 10.

    Returns:
        Path object composed of directory / random_name + extension.
    """

    # 1. Validations
    if not (
        (directory is None or type(directory) is str or isinstance(directory, Path))
        and type(extension) is str
        and extension.startswith(".")
        and type(name_length) is int
        and name_length > 0
    ):
        validate_directory_is_str_path_or_none(directory)
        validate_extension_is_str(extension)
        validate_extension_starts_with_dot(extension)
        validate_name_length_is_int(name_length)
        validate_name_length_is_positive(name_length)

    # 2. Calculation
    name = "".join(random.choices(string.ascii_lowercase, k=name_length))
    base_directory = Path(tempfile.gettempdir()) if directory is None else Path(directory)

    return base_directory / f"{name}{extension}"


_DESIGN_NOTES = """
# randomize_path

## Conceptual Overview
- Type: `pathlib.Path` (System File/Directory Path).
- Purpose: Represents object-oriented filesystem paths with cross-platform 
  path manipulation support.
- Use Case: Used for generating mock file locations, temporary export target 
  paths, file handler testing, and logging destination paths.

## Purpose & Architecture
`randomize_path` is a special stand-alone randomizer designed to construct 
valid `Path` objects with randomized lowercase filenames while preserving 
a specified directory structure and file extension.

## Design & Implementation Details
- Fast-path Validation: Validates that `directory` is `None`, a `str` or a `Path`, 
  `extension` is a string starting with `.`, and `name_length` is a positive integer. 
  Invokes explicit validators only when fast check fails.
- Construction Mechanism: Generates a stem of `name_length` lowercase ASCII 
  characters, concatenates the extension, and joins it to the target directory 
  using standard `Path` division operator `/`.
- Non-Existent Target: The generated path is purely structural and does not 
  create an actual file on the filesystem.

## Default Values & Edge Cases
- Default: `directory = None`, `extension = ".txt"`, `name_length = 10`.
- Default Directory: `None` is replaced by `tempfile.gettempdir()`. The earlier default `"/tmp"` exists only on Unix-like
  systems; on Windows it is a path that points nowhere useful. Only the name of the directory is asked for, nothing is created.
- Path Input: Accepts both string paths (e.g., `"/var/log"`) and existing `Path` 
  instances (e.g., `Path("/var/log")`).
- Multi-dot Extensions: Works with complex extensions provided they start with a dot 
  (e.g., `extension = ".tar.gz"`).
"""
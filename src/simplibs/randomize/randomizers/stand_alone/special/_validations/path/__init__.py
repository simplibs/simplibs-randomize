# Inners
from .validate_directory_is_str_path_or_none import validate_directory_is_str_path_or_none
from .validate_extension_is_str import validate_extension_is_str
from .validate_extension_starts_with_dot import validate_extension_starts_with_dot
from .validate_name_length_is_int import validate_name_length_is_int
from .validate_name_length_is_positive import validate_name_length_is_positive


_DESIGN_NOTES = """
# Path Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_path()`.

## Exported Functions

| Function                            | Description                                                                                     |
| :---------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_directory_is_str_path_or_none` | Enforces that `directory` is a string, a `Path` instance or `None`.                        |
| `validate_extension_is_str`         | Enforces that `extension` is strictly a string.                                                 |
| `validate_extension_starts_with_dot`| Enforces that `extension` starts with a dot (`'.'`).                                            |
| `validate_name_length_is_int`       | Enforces that `name_length` is strictly an integer.                                             |
| `validate_name_length_is_positive`  | Enforces that `name_length` is strictly positive (`> 0`).                                       |
"""
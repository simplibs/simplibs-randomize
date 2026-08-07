# Inners
from .validate_alphabet_is_not_empty import validate_alphabet_is_not_empty
from .validate_alphabet_is_str import validate_alphabet_is_str


_DESIGN_NOTES = """
# String Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_str()`.

## Exported Functions

| Function                               | Description                                                                                     |
| :------------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_alphabet_is_not_empty`       | Enforces that `alphabet` contains at least one character (`len(alphabet) > 0`).                 |
| `validate_alphabet_is_str`             | Enforces that `alphabet` is strictly a string.                                                  |
"""
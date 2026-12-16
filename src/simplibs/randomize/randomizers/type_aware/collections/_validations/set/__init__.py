# Inners
from .validate_set_type_args_len import validate_set_type_args_len
from .validate_set_type_origin import validate_set_type_origin


_DESIGN_NOTES = """
# Set Validations Sub-Package

## Purpose
Provides specialized validation utilities for `randomize_set()`.

## Exported Functions

| Function                      | Description                                                    |
| :---------------------------- | :------------------------------------------------------------- |
| `validate_set_type_args_len`  | Enforces that `set_type` defines exactly one type argument.    |
| `validate_set_type_origin`    | Enforces that `set_type` has `set` as its origin.              |

## Related
`max_attempts` validations are shared with `randomize_dict` and live in the parent `_validations` package.
"""

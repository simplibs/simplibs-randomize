# Inners
from .validate_max_attempts_is_int import validate_max_attempts_is_int
from .validate_max_attempts_is_non_negative import validate_max_attempts_is_non_negative
from .validate_set_type_args_len import validate_set_type_args_len
from .validate_set_type_origin import validate_set_type_origin


_DESIGN_NOTES = """
# Set Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_set()`.

## Exported Functions

| Function                             | Description                                                                                     |
| :----------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_max_attempts_is_int`       | Enforces that `max_attempts` is strictly an integer.                                             |
| `validate_max_attempts_is_non_negative`| Enforces that `max_attempts` is greater than or equal to `0`.                                  |
| `validate_set_type_args_len`         | Enforces that `set_type` defines exactly one type argument (`item_type`).                      |
| `validate_set_type_origin`           | Enforces that `set_type` has `set` as its origin.                                               |
"""
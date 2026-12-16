# Inners
from .raise_min_length_not_reached import raise_min_length_not_reached
from .validate_max_attempts_is_int import validate_max_attempts_is_int
from .validate_max_attempts_is_non_negative import validate_max_attempts_is_non_negative


_DESIGN_NOTES = """
# Collections Validations Sub-Package

## Purpose
Acts as the parent validation package for collection types, organizing specialized validation logic for dictionary, list, set and tuple, and the helpers shared by more than one of them.

## Sub-Packages & Modules

| Sub-Package | Description                                                               |
| :---------- | :------------------------------------------------------------------------ |
| `dict`      | Validation utilities for dictionary type arguments.                       |
| `list`      | Validation utilities for list type arguments.                             |
| `set`       | Validation utilities for set type arguments.                              |
| `tuple`     | Validation utilities for tuple shape and length constraints.              |

## Shared Functions (root of this package)

Used by both `randomize_set` and `randomize_dict`, which draw unique items.

| Function                                | Description                                                                          |
| :-------------------------------------- | :----------------------------------------------------------------------------------- |
| `raise_min_length_not_reached`          | Raises when too few unique items could be generated to satisfy `min_length`.         |
| `validate_max_attempts_is_int`          | Enforces that `max_attempts` is strictly an integer.                                 |
| `validate_max_attempts_is_non_negative` | Enforces that `max_attempts` is greater than or equal to `0`.                        |
"""

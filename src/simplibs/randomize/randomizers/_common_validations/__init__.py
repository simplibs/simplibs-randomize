# Inners
from .validate_max_length_is_int import validate_max_length_is_int
from .validate_max_length_is_non_negative import validate_max_length_is_non_negative
from .validate_min_length_is_int import validate_min_length_is_int
from .validate_min_length_is_non_negative import validate_min_length_is_non_negative
from .validate_min_length_le_max_length import validate_min_length_le_max_length


_DESIGN_NOTES = """
# Common Validations Sub-Package

## Purpose
Provides shared validation and exception-raising utilities used across both collection randomizers .

## Consuming Elements / Target Functions
- `randomize_dict`
- `randomize_list`
- `randomize_set`
- `randomize_tuple`
- `randomize_str`
- `randomize_bytes`

## Exported Functions

| Function                               | Description                                                                                     |
| :------------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_max_length_is_int`           | Enforces that `max_length` is strictly an integer.                                             |
| `validate_max_length_is_non_negative`  | Enforces that `max_length` is greater than or equal to `0`.                                     |
| `validate_min_length_is_int`           | Enforces that `min_length` is strictly an integer.                                             |
| `validate_min_length_is_non_negative`  | Enforces that `min_length` is greater than or equal to `0`.                                     |
| `validate_min_length_le_max_length`    | Enforces that `min_length` is less than or equal to `max_length`.                               |
"""
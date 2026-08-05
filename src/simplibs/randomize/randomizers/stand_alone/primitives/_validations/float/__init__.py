# Inners
from .validate_max_value_is_numeric import validate_max_value_is_numeric
from .validate_min_value_is_numeric import validate_min_value_is_numeric
from .validate_min_value_le_max_value import validate_min_value_le_max_value
from .validate_ndigits_is_int import validate_ndigits_is_int
from .validate_ndigits_is_non_negative import validate_ndigits_is_non_negative


_DESIGN_NOTES = """
# Float Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_float()`.

## Exported Functions

| Function                             | Description                                                                                     |
| :----------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_max_value_is_numeric`      | Enforces that `max_value` is a numeric type (`float` or `int`).                                 |
| `validate_min_value_is_numeric`      | Enforces that `min_value` is a numeric type (`float` or `int`).                                 |
| `validate_min_value_le_max_value`    | Enforces that `min_value` is less than or equal to `max_value`.                                 |
| `validate_ndigits_is_int`            | Enforces that `ndigits` is strictly an integer.                                                 |
| `validate_ndigits_is_non_negative`   | Enforces that `ndigits` is non-negative (`>= 0`).                                               |
"""
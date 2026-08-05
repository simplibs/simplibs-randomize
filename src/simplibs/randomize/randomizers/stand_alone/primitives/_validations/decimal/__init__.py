# Inners
from .validate_exponent_is_int import validate_exponent_is_int
from .validate_exponent_is_non_positive import validate_exponent_is_non_positive
from .validate_max_value_is_numeric import validate_max_value_is_numeric
from .validate_min_value_is_numeric import validate_min_value_is_numeric
from .validate_min_value_le_max_value import validate_min_value_le_max_value


_DESIGN_NOTES = """
# Decimal Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_decimal()`.

## Exported Functions

| Function                             | Description                                                                                     |
| :----------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_exponent_is_int`           | Enforces that `exponent` is strictly an integer.                                                |
| `validate_exponent_is_non_positive`  | Enforces that `exponent` is non-positive (`<= 0`).                                              |
| `validate_max_value_is_numeric`      | Enforces that `max_value` is a numeric type (`float` or `int`).                                 |
| `validate_min_value_is_numeric`      | Enforces that `min_value` is a numeric type (`float` or `int`).                                 |
| `validate_min_value_le_max_value`    | Enforces that `min_value` is less than or equal to `max_value`.                                 |
"""
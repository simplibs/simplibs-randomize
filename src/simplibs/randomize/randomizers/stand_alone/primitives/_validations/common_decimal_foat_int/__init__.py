# Inners
from .validate_max_value_is_numeric import validate_max_value_is_numeric
from .validate_min_value_is_numeric import validate_min_value_is_numeric
from .validate_min_value_le_max_value import validate_min_value_le_max_value


_DESIGN_NOTES = """
# Decimal Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for min and max (float / int) value.

## Consuming Elements / Target Functions
- `randomize_decimal`
- `randomize_float`
- `randomize_int` (only uses validate_min_value_le_max_value)


## Exported Functions

| Function                             | Description                                                                                     |
| :----------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_max_value_is_numeric`      | Enforces that `max_value` is a numeric type (`float` or `int`).                                 |
| `validate_min_value_is_numeric`      | Enforces that `min_value` is a numeric type (`float` or `int`).                                 |
| `validate_min_value_le_max_value`    | Enforces that `min_value` is less than or equal to `max_value`.                                 |
"""
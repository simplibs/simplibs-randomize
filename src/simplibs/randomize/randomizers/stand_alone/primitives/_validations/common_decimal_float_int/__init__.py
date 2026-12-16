# Inners
from .raise_no_value_in_range import raise_no_value_in_range
from .validate_max_value_is_finite import validate_max_value_is_finite
from .validate_max_value_is_numeric import validate_max_value_is_numeric
from .validate_min_value_is_finite import validate_min_value_is_finite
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
| `raise_no_value_in_range`            | Raises when no value of the requested precision lies inside `[min_value, max_value]`.            |
| `validate_max_value_is_finite`       | Enforces that `max_value` is finite (no `nan`, no infinity; for float also within float range).  |
| `validate_max_value_is_numeric`      | Enforces that `max_value` is a numeric type (`float` or `int`, and `Decimal` for decimal).       |
| `validate_min_value_is_finite`       | Enforces that `min_value` is finite (no `nan`, no infinity; for float also within float range).  |
| `validate_min_value_is_numeric`      | Enforces that `min_value` is a numeric type (`float` or `int`, and `Decimal` for decimal).       |
| `validate_min_value_le_max_value`    | Enforces that `min_value` is less than or equal to `max_value`.                                 |
"""
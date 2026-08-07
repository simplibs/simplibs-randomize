# Inners
from .validate_exponent_is_int import validate_exponent_is_int
from .validate_exponent_is_non_positive import validate_exponent_is_non_positive


_DESIGN_NOTES = """
# Decimal Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_decimal()`.

## Exported Functions

| Function                             | Description                                                                                     |
| :----------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_exponent_is_int`           | Enforces that `exponent` is strictly an integer.                                                |
| `validate_exponent_is_non_positive`  | Enforces that `exponent` is non-positive (`<= 0`).                                              |
"""
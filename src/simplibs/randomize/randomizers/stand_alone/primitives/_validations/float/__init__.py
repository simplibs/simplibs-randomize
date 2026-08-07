# Inners
from .validate_ndigits_is_int import validate_ndigits_is_int
from .validate_ndigits_is_non_negative import validate_ndigits_is_non_negative


_DESIGN_NOTES = """
# Float Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_float()`.

## Exported Functions

| Function                             | Description                                                                                     |
| :----------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_ndigits_is_int`            | Enforces that `ndigits` is strictly an integer.                                                 |
| `validate_ndigits_is_non_negative`   | Enforces that `ndigits` is non-negative (`>= 0`).                                               |
"""
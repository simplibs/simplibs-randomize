# Inners
from .validate_true_probability_in_range import validate_true_probability_in_range
from .validate_true_probability_is_numeric import validate_true_probability_is_numeric


_DESIGN_NOTES = """
# Bool Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_bool()`.

## Exported Functions

| Function                              | Description                                                                                     |
| :------------------------------------ | :---------------------------------------------------------------------------------------------- |
| `validate_true_probability_in_range`  | Enforces that `true_probability` stays within the `[0.0, 1.0]` bounds.                           |
| `validate_true_probability_is_numeric`| Enforces that `true_probability` is a `float` or an `int` (not a `bool`).                       |
"""

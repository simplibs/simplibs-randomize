# Inners
from .validate_true_probability_in_range import validate_true_probability_in_range
from .validate_true_probability_is_float import validate_true_probability_is_float


_DESIGN_NOTES = """
# Bool Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_bool()`.

## Exported Functions

| Function                             | Description                                                                                     |
| :----------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_true_probability_in_range` | Enforces that `true_probability` stays within the `[0.0, 1.0]` bounds.                           |
| `validate_true_probability_is_float` | Enforces that `true_probability` is strictly a floating-point number.                          |
"""
# Inners
from .validate_tuple_fixed_shape_has_no_lengths import validate_tuple_fixed_shape_has_no_lengths
from .validate_tuple_type_origin import validate_tuple_type_origin


_DESIGN_NOTES = """
# Tuple Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_tuple()`.

## Exported Functions

| Function                                     | Description                                                                                          |
| :------------------------------------------- | :--------------------------------------------------------------------------------------------------- |
| `validate_tuple_fixed_shape_has_no_lengths`  | Enforces that `min_length` and `max_length` are unset for a fixed-shape tuple type.                  |
| `validate_tuple_type_origin`                 | Enforces that `tuple_type` has `tuple` as its origin.                                                |
"""

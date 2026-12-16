# Inners
from .validate_none_probability_in_range import validate_none_probability_in_range
from .validate_none_probability_is_numeric import validate_none_probability_is_numeric
from .validate_union_type_has_args import validate_union_type_has_args
from .validate_union_type_is_union import validate_union_type_is_union


_DESIGN_NOTES = """
# Union Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_union()`.

## Exported Functions

| Function                                    | Description                                                                                     |
| :------------------------------------------ | :---------------------------------------------------------------------------------------------- |
| `validate_none_probability_in_range`        | Enforces that `none_probability` is strictly within `[0.0, 1.0]`.                               |
| `validate_none_probability_is_numeric`      | Enforces that `none_probability` is a Python `float` or `int` (not a `bool`).                   |
| `validate_union_type_has_args`              | Enforces that a parameterized `Union` contains at least one type argument.                      |
| `validate_union_type_is_union`              | Enforces that `union_type` has `UnionType` as its origin.                                       |
"""
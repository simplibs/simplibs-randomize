# Inners
from .validate_dict_type_agrs_len import validate_dict_type_agrs_len
from .validate_dict_type_origin import validate_dict_type_origin


_DESIGN_NOTES = """
# Dict Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_dict()`.

## Exported Functions

| Function                    | Description                                                                                     |
| :-------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_dict_type_agrs_len`| Enforces that `dict_type` defines exactly two type arguments (`key_type` and `value_type`).     |
| `validate_dict_type_origin` | Enforces that `dict_type` has `dict` as its origin.                                             |
"""
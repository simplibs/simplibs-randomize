# Inners
from .validate_tuple_type_args_not_empty import validate_tuple_type_args_not_empty
from .validate_tuple_type_origin import validate_tuple_type_origin


_DESIGN_NOTES = """
# Tuple Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_tuple()`.

## Exported Functions

| Function                          | Description                                                                                     |
| :-------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_tuple_type_args_not_empty`| Enforces that `tuple_type` defines at least one type argument.                                   |
| `validate_tuple_type_origin`      | Enforces that `tuple_type` has `tuple` as its origin.                                           |
"""
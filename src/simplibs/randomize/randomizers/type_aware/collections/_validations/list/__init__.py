# Inners
from .validate_list_type_args_len import validate_list_type_args_len
from .validate_list_type_origin import validate_list_type_origin


_DESIGN_NOTES = """
# List Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_list()`.

## Exported Functions

| Function                     | Description                                                                                     |
| :--------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_list_type_args_len`| Enforces that `list_type` defines exactly one type argument (`item_type`).                     |
| `validate_list_type_origin`  | Enforces that `list_type` has `list` as its origin.                                             |
"""
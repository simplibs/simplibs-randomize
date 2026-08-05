# Inners
from .validate_enum_type_has_members import validate_enum_type_has_members
from .validate_enum_type_is_class import validate_enum_type_is_class
from .validate_enum_type_is_enum import validate_enum_type_is_enum
from .validate_exclude_is_iterable_or_none import validate_exclude_is_iterable_or_none
from .validate_exclude_members_belong_to_enum import validate_exclude_members_belong_to_enum
from .validate_exclude_not_all_members import validate_exclude_not_all_members


_DESIGN_NOTES = """
# Enum Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_enum()`.

## Exported Functions

| Function                                    | Description                                                                                     |
| :------------------------------------------ | :---------------------------------------------------------------------------------------------- |
| `validate_enum_type_has_members`            | Enforces that an `Enum` class contains at least one member.                                    |
| `validate_enum_type_is_class`               | Enforces that `enum_type` is strictly a Python class (type).                                    |
| `validate_enum_type_is_enum`                | Enforces that `enum_type` inherits from `enum.Enum`.                                            |
| `validate_exclude_is_iterable_or_none`      | Enforces that the `exclude` parameter is either `None` or an `Iterable`.                        |
| `validate_exclude_members_belong_to_enum`   | Enforces that all items in `exclude` belong to the target `enum_type`.                          |
| `validate_exclude_not_all_members`          | Enforces that exclusions do not eliminate all available enum members.                           |
"""
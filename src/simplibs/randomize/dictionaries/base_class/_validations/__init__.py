# Inners
from .raise_subclass_key_is_not_a_type import raise_subclass_key_is_not_a_type
from .validate_key_is_none import validate_key_is_none
from .validate_value_is_not_callable import validate_value_is_not_callable


_DESIGN_NOTES = """
# Base Class Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `RandomizerBase` and `SubclassRandomizers` registry insertions.

## Exported Functions

| Function                          | Description                                                                                     |
| :-------------------------------- | :---------------------------------------------------------------------------------------------- |
| `raise_subclass_key_is_not_a_type`| Enforces that keys registered within `SubclassRandomizers` are valid Python class types.         |
| `validate_key_is_none`            | Enforces that registration keys within registries are never `None`.                            |
| `validate_value_is_not_callable`  | Enforces that values mapped to registry keys are valid callable generator functions.           |
"""
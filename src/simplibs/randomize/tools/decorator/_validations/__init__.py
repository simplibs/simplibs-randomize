# Inners
from .raise_param_name_is_not_str import raise_param_name_is_not_str


_DESIGN_NOTES = """
# Decorator Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for the `@value_type_name` decorator factory.

## Exported Functions

| Function                    | Description                                                                                     |
| :-------------------------- | :---------------------------------------------------------------------------------------------- |
| `raise_param_name_is_not_str`| Signals that a non-string argument was passed as a parameter name to the decorator.            |
"""
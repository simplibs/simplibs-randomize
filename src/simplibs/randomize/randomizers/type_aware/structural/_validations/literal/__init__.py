# Inners
from .validate_literal_type_has_values import validate_literal_type_has_values
from .validate_literal_type_is_literal import validate_literal_type_is_literal


_DESIGN_NOTES = """
# Literal Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_literal()`.

## Exported Functions

| Function                            | Description                                                                                     |
| :---------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_literal_type_has_values`  | Enforces that a parameterized `Literal` contains at least one value argument.                   |
| `validate_literal_type_is_literal`  | Enforces that `literal_type` has `Literal` as its origin.                                       |
"""
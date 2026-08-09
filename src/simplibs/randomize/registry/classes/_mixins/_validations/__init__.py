# Inners
from .raise_key_not_found import raise_key_not_found
from .raise_pop_key_not_found import raise_pop_key_not_found
from .validate_key_is_from_defaults import validate_key_is_from_defaults
from .validate_key_is_from_globals import validate_key_is_from_globals
from .validate_key_is_none import validate_key_is_none
from .validate_value_is_not_callable import validate_value_is_not_callable


_DESIGN_NOTES = """
# Registry Validations Sub-Package

## Purpose
Provides specialized conditional validation utilities and exception-raising helpers for registry mutations and lookups.

## Exported Functions

| Function                       | Description                                                                                     |
| :----------------------------- | :---------------------------------------------------------------------------------------------- |
| `raise_key_not_found`          | Raises a structured `RandomizeError` wrapping a `KeyError` when a target key is missing.        |
| `raise_pop_key_not_found`      | Raises a structured error when popping a missing key without an explicit fallback default.      |
| `validate_key_is_from_defaults`| Ensures built-in default randomizer keys are not accidentally deleted or removed.               |
| `validate_key_is_from_globals` | Ensures global singleton keys cannot be deleted directly from local registry scopes.            |
| `validate_key_is_none`         | Enforces that registration keys are never `None`.                                              |
| `validate_value_is_not_callable`| Enforces that values registered against keys are valid callable generator functions.           |
"""
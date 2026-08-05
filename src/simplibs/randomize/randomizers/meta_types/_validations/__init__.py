# Inners
from .validate_choices import validate_choices


_DESIGN_NOTES = """
# Meta-Types Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for meta-type randomizers (such as `randomize_any`).

## Exported Functions

| Function          | Description                                                                                     |
| :---------------- | :---------------------------------------------------------------------------------------------- |
| `validate_choices`| Enforces that candidate choice types for `randomize_any()` are present in global registries.    |
"""
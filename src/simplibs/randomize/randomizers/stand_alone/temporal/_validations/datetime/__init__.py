# Inners
from .validate_start_end_same_awareness import validate_start_end_same_awareness


_DESIGN_NOTES = """
# Datetime Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_datetime()` that do not apply to `randomize_date()`.

## Exported Functions

| Function                             | Description                                                                          |
| :----------------------------------- | :----------------------------------------------------------------------------------- |
| `validate_start_end_same_awareness`  | Enforces that `start` and `end` are both naive or both timezone-aware.               |
"""

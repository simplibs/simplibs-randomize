_DESIGN_NOTES = """
# Collections Validations Sub-Package

## Purpose
Acts as the parent validation package for collection types, organizing specialized validation logic for dictionary, list, set, tuple, and shared collection parameters.

## Sub-Packages & Modules

| Sub-Package | Description                                                               |
| :---------- | :------------------------------------------------------------------------ |
| `common`    | Shared validation utilities for length boundaries and type checks.        |
| `dict`      | Validation utilities for dictionary keys, values, and size constraints.   |
| `list`      | Validation utilities for list size, uniqueness, and element constraints.  |
| `set`       | Validation utilities for set size and element constraints.                |
| `tuple`     | Validation utilities for tuple fixed length and element constraints.      |
"""
_DESIGN_NOTES = """
# Structural Validations Sub-Package

## Purpose
Acts as the parent validation package for structural types, organizing specialized validation logic for enums, literals, unions, and complex structural type-hints.

## Sub-Packages & Modules

| Sub-Package | Description                                                               |
| :---------- | :------------------------------------------------------------------------ |
| `enum`      | Validation utilities for Enum class inheritance, members, and exclusions. |
| `literal`   | Validation utilities for Literal type origin and value counts.            |
| `union`     | Validation utilities for Union alternatives, bounds, and probabilities.   |
"""
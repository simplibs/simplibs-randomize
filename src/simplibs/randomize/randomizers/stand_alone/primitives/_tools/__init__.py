# Inners
from .get_grid_bounds import get_grid_bounds
from .to_decimal import to_decimal


_DESIGN_NOTES = """
# Primitives Tools Sub-Package

## Purpose
Small calculation steps shared by the primitive randomizers that draw from a decimal grid.

## Consuming Elements / Target Functions
- `randomize_float`
- `randomize_decimal`

## Exported Functions

| Function          | Description                                                                          |
| :---------------- | :----------------------------------------------------------------------------------- |
| `get_grid_bounds` | Finds the first and the last point of a decimal grid that lies inside an interval.    |
| `to_decimal`      | Converts an `int`, `float` or `Decimal` bound to `Decimal` the way the user wrote it. |
"""

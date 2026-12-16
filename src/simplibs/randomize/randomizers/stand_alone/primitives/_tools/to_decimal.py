from decimal import Decimal


def to_decimal(
    value: int | float | Decimal,
) -> Decimal:
    """Converts a bound to Decimal the way the user wrote it: 0.1 becomes Decimal('0.1')."""

    if isinstance(value, Decimal):
        return value

    if type(value) is float:
        return Decimal(repr(value))

    return Decimal(value)


_DESIGN_NOTES = """
# to_decimal Helper

## Conceptual Overview
- Type: Value Conversion Utility.
- Purpose: Turns a bound of `randomize_decimal` (`int`, `float` or `Decimal`) into a `Decimal`.
- Role in Architecture: Lets the bounds mean what the user typed.

## Design & Implementation Details
- Floats via `repr`: `Decimal(0.1)` is the exact binary value 0.1000000000000000055..., which would silently exclude the
  grid point `0.10` from a range that starts at `0.1`. `Decimal(repr(0.1))` is `Decimal('0.1')`.
- `Decimal` Passes Through: A `Decimal` bound is already exact.
"""

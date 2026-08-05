from types import MappingProxyType
from decimal import Decimal
# Inners
from .randomize_bool import randomize_bool
from .randomize_bytes import randomize_bytes
from .randomize_decimal import randomize_decimal
from .randomize_float import randomize_float
from .randomize_int import randomize_int
from .randomize_str import randomize_str


ALL_RPRIMITIVES = MappingProxyType({
    bool: randomize_bool,
    int: randomize_int,
    float: randomize_float,
    str: randomize_str,
    bytes: randomize_bytes,
    Decimal: randomize_decimal,
})

__all__ = [
    "ALL_RPRIMITIVES",
    "randomize_bool",
    "randomize_bytes",
    "randomize_decimal",
    "randomize_float",
    "randomize_int",
    "randomize_str",
]


_DESIGN_NOTES = """
# Primitive Stand-Alone Randomizers Sub-Package

## Purpose
Provides stand-alone randomizer functions for core Python primitive data types and scalar values 
(booleans, integers, floats, strings, byte sequences, and precise fixed-point decimal numbers). 
It encapsulates leaf-level generation logic and exports an immutable type-to-randomizer mapping.

## Immutable Registry Design
The mapping `ALL_RPRIMITIVES` is wrapped inside a `types.MappingProxyType`. This ensures the 
default primitive type mappings are strictly read-only and protected against runtime mutation 
or accidental side effects from outer modules.

## Exported Registry

| Component           | Type             | Description                                                                     |
| :------------------ | :--------------- | :------------------------------------------------------------------------------ |
| `ALL_RPRIMITIVES`   | `MappingProxyType` | Read-only registry mapping native primitive types to their generator functions. |
| `randomize_bool`    | Function         | Generates random boolean values with optional probability weights.             |
| `randomize_bytes`   | Function         | Generates random byte strings of specified length range.                        |
| `randomize_decimal` | Function         | Generates random fixed-point `Decimal` instances within bounded range.          |
| `randomize_float`   | Function         | Generates random floating-point numbers within bounded range.                   |
| `randomize_int`     | Function         | Generates random integer numbers within bounded range.                          |
| `randomize_str`     | Function         | Generates random text strings with customizable character sets and lengths.     |
"""
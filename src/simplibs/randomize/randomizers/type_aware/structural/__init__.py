from typing import Literal, Union
from types import MappingProxyType, UnionType
from enum import Enum, EnumType, EnumMeta
# Inners
from .randomize_literal import randomize_literal
from .randomize_union import randomize_union
from .randomize_enum import randomize_enum


ALL_STRUCTURAL = MappingProxyType({
    Literal: randomize_literal,
    UnionType: randomize_union,
    Union: randomize_union,
    Enum: randomize_enum,
    EnumType: randomize_enum,
    EnumMeta: randomize_enum,
})

__all__ = [
    "ALL_STRUCTURAL",
    "randomize_enum",
    "randomize_literal",
    "randomize_union",
]


_DESIGN_NOTES = """
# Structural Type-Aware Randomizers Sub-Package

## Purpose
Provides type-aware randomizer functions for complex structural typing constructs 
(discriminated literals, union/variant types, and enumeration classes). It encapsulates 
type inspection logic and exports an immutable mapping of structural origins to their generator callables.

## Immutable Registry & Type Alias Strategy
The mapping `ALL_STRUCTURAL` is wrapped inside a `types.MappingProxyType` to guarantee 
read-only immutability. 

To ensure robust dispatch across Python 3.11+ typing system variations:
- **Union Routing:** Both `typing.Union` and native `types.UnionType` (the `|` syntax origin) 
  are registered to `randomize_union`.
- **Enum Routing:** `enum.Enum`, `types.EnumType` (the modern Python 3.11+ metaclass alias), 
  and legacy `enum.EnumMeta` are explicitly mapped to `randomize_enum` to ensure non-failing 
  dispatch regardless of how Enum classes/types are inspected.

## Exported Registry

| Component          | Type               | Description                                                                     |
| :----------------- | :----------------- | :------------------------------------------------------------------------------ |
| `ALL_STRUCTURAL`   | `MappingProxyType` | Read-only registry mapping structural types and aliases to generator functions. |
| `randomize_enum`   | Function           | Randomly selects a member from a given `Enum` class with exclusion support.     |
| `randomize_literal`| Function           | Randomly selects one constant value from a `Literal[...]` type hint.            |
| `randomize_union`  | Function           | Evaluates variant branches of `Union` / `A | B` hints with probabilistic `None`. |
"""
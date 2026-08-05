from types import MappingProxyType
# Inners
from .collections import (
    ALL_COLLECTIONS,
    randomize_dict,
    randomize_list,
    randomize_set,
    randomize_tuple,
)
from .structural import (
    ALL_STRUCTURAL,
    randomize_enum,
    randomize_literal,
    randomize_union,
)


ALL_TYPE_AWARE = MappingProxyType({
    **ALL_COLLECTIONS,
    **ALL_STRUCTURAL,
})

__all__ = [
    # Aggregated Registry
    "ALL_TYPE_AWARE",
    # Collections
    "ALL_COLLECTIONS",
    "randomize_dict",
    "randomize_list",
    "randomize_set",
    "randomize_tuple",
    # Structural
    "ALL_STRUCTURAL",
    "randomize_enum",
    "randomize_literal",
    "randomize_union",
]


_DESIGN_NOTES = """
# Master Type-Aware Randomizers Aggregation Sub-Package

## Purpose
Serves as the centralized aggregation gateway for all type-aware complex randomizers 
(parameterized container collections and structural typing constructs). It merges 
category-level read-only registries into `ALL_TYPE_AWARE` and re-exports all individual functions.

## Immutable Registry Design
The consolidated mapping `ALL_TYPE_AWARE` merges `ALL_COLLECTIONS` and `ALL_STRUCTURAL` 
into a single `types.MappingProxyType`. This guarantees that the aggregated type-aware 
dispatch dictionary remains completely immutable at runtime.

## Consolidated Exported Registry

| Category        | Description                                                                                     |
| :-------------- | :---------------------------------------------------------------------------------------------- |
| **Collections** | Generator functions and registry for parameterized standard container types.                     |
| **Structural**  | Generator functions and registry for structural constructs (Literal, Union, Enum).             |
| **Aggregate**   | Combined read-only mapping of all type-aware origins and aliases to their randomizer callables. |
"""
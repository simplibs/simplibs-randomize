from types import MappingProxyType
from typing import Dict, List, Set, Tuple
# Inners
from .randomize_dict import randomize_dict
from .randomize_list import randomize_list
from .randomize_set import randomize_set
from .randomize_tuple import randomize_tuple


ALL_COLLECTIONS = MappingProxyType({
    dict: randomize_dict,
    list: randomize_list,
    set: randomize_set,
    tuple: randomize_tuple,
    Dict: randomize_dict,
    List: randomize_list,
    Set: randomize_set,
    Tuple: randomize_tuple,
})

__all__ = [
    "ALL_COLLECTIONS",
    "randomize_dict",
    "randomize_list",
    "randomize_set",
    "randomize_tuple",
]


_DESIGN_NOTES = """
# Collections Type-Aware Randomizers Sub-Package

## Purpose
Provides type-aware collection randomizer functions for standard Python container types 
(dictionaries, lists, sets, and tuples). It handles generic type parameter unpacking 
and exports an immutable type-to-randomizer mapping.

## Immutable Registry Design
The mapping `ALL_COLLECTIONS` is wrapped inside a `types.MappingProxyType`. This ensures the 
default collection type mappings are strictly read-only and protected against runtime mutation 
or accidental modification.

## Exported Registry

| Component         | Type               | Description                                                                     |
| :---------------- | :----------------- | :------------------------------------------------------------------------------ |
| `ALL_COLLECTIONS` | `MappingProxyType` | Read-only registry mapping container origins to their generator functions.       |
| `randomize_dict`  | Function           | Generates parameterized `dict[K, V]` mappings with random key-value pairs.      |
| `randomize_list`  | Function           | Generates parameterized `list[T]` sequences with random elements.              |
| `randomize_set`   | Function           | Generates parameterized `set[T]` collections with unique elements.             |
| `randomize_tuple` | Function           | Generates parameterized `tuple[T, ...]` immutable sequences with random items. |
"""
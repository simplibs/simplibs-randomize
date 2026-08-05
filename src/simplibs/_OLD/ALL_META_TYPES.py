from types import MappingProxyType
from typing import Any
from types import NoneType
# Inners
from .randomize_any import randomize_any
from .get_none import get_none


ALL_META_TYPES = MappingProxyType({
    Any: randomize_any,
    NoneType: get_none,
})

__all__ = [
    "ALL_META_TYPES",
    "get_none",
    "randomize_any",
]


_DESIGN_NOTES = """
# Meta-Types Randomizers Sub-Package

## Purpose
Provides randomizer functions for special Python typing markers and meta-types 
(such as `typing.Any` and `types.NoneType`). It encapsulates top-level type fallback logic 
and exports an immutable mapping for meta-type resolution.

## Immutable Registry Design
The mapping `ALL_META_TYPES` is wrapped inside a `types.MappingProxyType`. This ensures the 
meta-type registry remains strictly read-only and protected against runtime mutation 
or accidental modifications.

## Exported Registry

| Component        | Type               | Description                                                                     |
| :--------------- | :----------------- | :------------------------------------------------------------------------------ |
| `ALL_META_TYPES` | `MappingProxyType` | Read-only registry mapping meta-types (`Any`, `NoneType`) to generator functions.|
| `get_none`       | Function           | Deterministic randomizer returning `None` for `NoneType` / `None` type hints.   |
| `randomize_any`  | Function           | Fallback randomizer generating arbitrary primitive values when type is `Any`.   |
"""
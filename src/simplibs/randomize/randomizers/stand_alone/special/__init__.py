from types import MappingProxyType
from pathlib import Path
from uuid import UUID
# Inners
from .randomize_path import randomize_path
from .randomize_uuid import randomize_uuid


ALL_SPECIAL = MappingProxyType({
    Path: randomize_path,
    UUID: randomize_uuid,
})

__all__ = [
    "ALL_SPECIAL",
    "randomize_path",
    "randomize_uuid",
]


_DESIGN_NOTES = """
# Special Stand-Alone Randomizers Sub-Package

## Purpose
Provides stand-alone randomizer functions for specialized Python standard library types 
(filesystem paths and universally unique identifiers). It encapsulates domain-specific 
generation logic and exports an immutable type-to-randomizer mapping.

## Immutable Registry Design
The mapping `ALL_SPECIAL` is wrapped inside a `types.MappingProxyType`. This ensures the 
default special type mappings are strictly read-only and protected against runtime mutation 
or accidental modification from external calls.

## Exported Registry

| Component        | Type               | Description                                                                     |
| :--------------- | :----------------- | :------------------------------------------------------------------------------ |
| `ALL_SPECIAL`    | `MappingProxyType` | Read-only registry mapping special standard types to their generator functions. |
| `randomize_path` | Function           | Generates random `pathlib.Path` instances (relative/absolute file & directory). |
| `randomize_uuid` | Function           | Generates random `uuid.UUID` objects across supported UUID versions (v1-v5).   |
"""
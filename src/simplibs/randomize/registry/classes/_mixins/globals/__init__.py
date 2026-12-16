# Inners
from .KeyCheckers import KeyCheckers
from .MappingDunders import MappingDunders
from .MappingMethods import MappingMethods
from .SubclassMethods import SubclassMethods


_DESIGN_NOTES = """
# Globals Mixins Sub-Package

## Purpose
Provides mixin classes implementing global singleton registry behavior.

## Exported Mixin Classes

| Component        | Type  | Description                                                                                     |
| :--------------- | :---- | :---------------------------------------------------------------------------------------------- |
| `KeyCheckers`     | Mixin | Provides inspection helpers and key categorization for global registries.                     |
| `MappingDunders` | Mixin | Implements core `MutableMapping` dunder protocols (`__getitem__`, `__setitem__`, etc.).       |
| `MappingMethods` | Mixin | Implements derived mapping manipulation methods (`clear`, `pop`).                              |
| `SubclassMethods`| Mixin | Implements subclass inheritance resolution and dynamic type searches.                          |
"""
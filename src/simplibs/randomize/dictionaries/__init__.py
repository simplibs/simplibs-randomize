# Inners
from .base_class import RandomizerBase, SubclassRandomizers
from .GLOBAL_RANDOMIZERS import GLOBAL_RANDOMIZERS
from .SUBCLASSES_RANDOMIZERS import (
    SUBCLASSES_RANDOMIZERS,
    add_subclass_randomizer,
    add_subclass_randomizers,
    remove_subclass_randomizer,
    remove_subclass_randomizers,
    remove_all_subclass_randomizers,
    search_subclass_randomizer,
)
from .USER_RANDOMIZERS import (
    USER_RANDOMIZERS,
    add_randomizer,
    add_randomizers,
    remove_randomizer,
    remove_randomizers,
    remove_all_randomizers,
)


__all__ = [
    # Master ChainMap & Base Classes
    "GLOBAL_RANDOMIZERS",
    "RandomizerBase",
    "SubclassRandomizers",
    # User Randomizers Registry & Functions
    "USER_RANDOMIZERS",
    "add_randomizer",
    "add_randomizers",
    "remove_randomizer",
    "remove_randomizers",
    "remove_all_randomizers",
    # Subclass Randomizers Registry & Functions
    "SUBCLASSES_RANDOMIZERS",
    "add_subclass_randomizer",
    "add_subclass_randomizers",
    "remove_subclass_randomizer",
    "remove_subclass_randomizers",
    "remove_all_subclass_randomizers",
    "search_subclass_randomizer",
]


_DESIGN_NOTES = """
# Dynamic Dictionaries Master Package

## Purpose
Serves as the centralized access point for runtime-mutable randomizer registries, base dictionary 
structures, and global helper functions. It exposes both direct dictionary instances and functional 
proxies for user and inheritance-based randomizer management.

## Package Architecture & Exported Components

| Category               | Description                                                                                     |
| :--------------------- | :---------------------------------------------------------------------------------------------- |
| **Master Lookup**      | The unified `GLOBAL_RANDOMIZERS` ChainMap combining user, subclass, and default registries.    |
| **Base Classes**       | Core `RandomizerBase` and inheritance-aware `SubclassRandomizers` dictionary implementations.   |
| **User Registrations** | The `USER_RANDOMIZERS` singleton and function proxies (`add_randomizer`, `remove_randomizer`).|
| **Subclass Lookup**    | The `SUBCLASSES_RANDOMIZERS` singleton and hierarchy search helpers (`search_subclass_randomizer`).|
"""
# Inners
from .base_class import SubclassRandomizers


# ---------------------------------------------------------
# Singleton Instance of the Subclass Registry
# ---------------------------------------------------------
SUBCLASSES_RANDOMIZERS = SubclassRandomizers()


# ---------------------------------------------------------
# Exported Functions for Adding Entries
# ---------------------------------------------------------
add_subclass_randomizer = SUBCLASSES_RANDOMIZERS.add
add_subclass_randomizers = SUBCLASSES_RANDOMIZERS.add_many


# ---------------------------------------------------------
# Exported Functions for Removing Entries
# ---------------------------------------------------------
remove_subclass_randomizer = SUBCLASSES_RANDOMIZERS.remove
remove_subclass_randomizers = SUBCLASSES_RANDOMIZERS.remove_many
remove_all_subclass_randomizers = SUBCLASSES_RANDOMIZERS.remove_all


# ---------------------------------------------------------
# Exported Functions for Subclass Search
# ---------------------------------------------------------
search_subclass_randomizer = SUBCLASSES_RANDOMIZERS.search


__all__ = [
    "SUBCLASSES_RANDOMIZERS",
    "add_subclass_randomizer",
    "add_subclass_randomizers",
    "remove_subclass_randomizer",
    "remove_subclass_randomizers",
    "remove_all_subclass_randomizers",
    "search_subclass_randomizer",
]


_DESIGN_NOTES = """
# SUBCLASSES_RANDOMIZERS Singleton & Public Subclass Registration API

## Conceptual Overview
- Type: `SubclassRandomizers` Singleton Instance & Function Proxies.
- Purpose: Primary global runtime registry for custom base-class randomizers evaluated via `issubclass`.
- Role in Architecture: Resolves randomizers for derived classes whose base types are registered globally, 
  sitting between `USER_RANDOMIZERS` and `ALL_DEFAULT` in global lookup precedence.

## Dual API Ergonomics
Provides two distinct patterns for registering base-class randomizers:
1. **Direct Dictionary Interface (`SUBCLASSES_RANDOMIZERS`):** Inherits full `MutableMapping` behavior 
   with strict type checking requiring keys to be instances of `type`.
2. **Exported Function Proxies (`add_subclass_randomizer`, `search_subclass_randomizer`, etc.):** 
   High-level functional wrappers bound directly to the singleton methods.

## Public Helper Functions Mapping
- `add_subclass_randomizer(key, value)`: Registers a generator callable for a base class type.
- `add_subclass_randomizers(mapping)`: Batch-registers base-class-to-generator pairs.
- `remove_subclass_randomizer(key)`: Safely removes a base class registration.
- `remove_subclass_randomizers(keys)`: Batch-removes multiple base class registrations.
- `remove_all_subclass_randomizers()`: Flushes all subclass registrations.
- `search_subclass_randomizer(value_type)`: Performs an `issubclass` search across registered base classes.
"""
# Inners
from .base_class import RandomizerBase


# ---------------------------------------------------------
# Singleton Instance of the User Registry
# ---------------------------------------------------------
USER_RANDOMIZERS = RandomizerBase()


# ---------------------------------------------------------
# Exported Functions for Adding Entries
# ---------------------------------------------------------
add_randomizer = USER_RANDOMIZERS.add
add_randomizers = USER_RANDOMIZERS.add_many


# ---------------------------------------------------------
# Exported Functions for Removing Entries
# ---------------------------------------------------------
remove_randomizer = USER_RANDOMIZERS.remove
remove_randomizers = USER_RANDOMIZERS.remove_many
remove_all_randomizers = USER_RANDOMIZERS.remove_all


__all__ = [
    "USER_RANDOMIZERS",
    "add_randomizer",
    "add_randomizers",
    "remove_randomizer",
    "remove_randomizers",
    "remove_all_randomizers",
]


_DESIGN_NOTES = """
# USER_RANDOMIZERS Singleton & Public Registration API

## Conceptual Overview
- Type: `RandomizerBase` Singleton Instance & Function Proxies.
- Purpose: Acts as the primary global runtime registry for user-defined type randomizers.
- Role in Architecture: Holds custom user mappings that override default built-in randomizers 
  during global type resolution.

## Dual API Ergonomics
To provide a flexible interface for different coding styles, this module offers two distinct access patterns:
1. **Direct Dictionary Interface (`USER_RANDOMIZERS`):** Because `RandomizerBase` inherits from `MutableMapping`, 
   users can interact with `USER_RANDOMIZERS` using standard Python dictionary syntax 
   (`USER_RANDOMIZERS[MyType] = my_func`, `.update()`, `.pop()`, `.clear()`).
2. **Exported Function Proxies (`add_randomizer`, `remove_randomizer`, etc.):** High-level functional aliases 
   bound directly to the singleton methods. Useful for users who prefer explicit function calls 
   over direct container manipulation.

## Public Helper Functions Mapping
- `add_randomizer(key, value)`: Binds a custom generator function to a specific type hint or key.
- `add_randomizers(mapping)`: Batch-registers a dictionary/mapping of type-to-generator bindings.
- `remove_randomizer(key)`: Safely removes a specific type registration, returning the popped callable or `None`.
- `remove_randomizers(keys)`: Batch-removes multiple type registrations.
- `remove_all_randomizers()`: Flushes the global user registry, resetting it to an empty state.
"""
# Inners
from .classes.RandomizersRegistry import RandomizersRegistry

# ---------------------------------------------------------
# Singleton Instance of the User Registry
# ---------------------------------------------------------
RANDOMIZERS = RandomizersRegistry()
"""Default global singleton registry instance allowing user-defined randomizer overrides

and system-wide fallback management.
"""

# ---------------------------------------------------------
# Exported Functions for Adding Entries
# ---------------------------------------------------------
add_randomizer = RANDOMIZERS.add
add_randomizers = RANDOMIZERS.add_many

# ---------------------------------------------------------
# Exported Functions for Removing Entries
# ---------------------------------------------------------
remove_randomizer = RANDOMIZERS.remove
remove_randomizers = RANDOMIZERS.remove_many
reset_randomizers = RANDOMIZERS.reset

# ---------------------------------------------------------
# Exported Functions for Subclass Search
# ---------------------------------------------------------
subclass_search = RANDOMIZERS.subclass_search


_DESIGN_NOTES = """
# RANDOMIZERS Singleton Module

## Conceptual Overview
- Type: Default Global Singleton Instance & Function Exporter.
- Purpose: Instantiates the default global `RandomizersRegistry` and extracts bound 
  method aliases for direct, module-level usage across the global namespace.
- Role in Architecture: Serves as the central repository for global custom randomizers, 
  bridging object-oriented registry capabilities with functional programming conveniences.

## Purpose & Architecture
- By instantiating `RANDOMIZERS = RandomizersRegistry()`, the library provides a ready-to-use 
  global state. 
- Exporting bound methods like `add_randomizer`, `remove_randomizer`, and `subclass_search` 
  directly from the singleton allows developers to interact with the global registry without 
  needing to reference the container object explicitly.

## Design & Implementation Details
- **Alias Extraction:** Exposes instance methods as top-level module functions 
  (`add_randomizer`, `reset_randomizers`, etc.) to streamline user interaction 
  and preserve backward-compatible functional interfaces.
"""
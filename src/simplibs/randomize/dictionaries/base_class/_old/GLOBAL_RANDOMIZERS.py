from collections import ChainMap
# Outers
from ..randomizers import ALL_DEFAULT
# Inners
from .USER_RANDOMIZERS import USER_RANDOMIZERS
from .SUBCLASSES_RANDOMIZERS import SUBCLASSES_RANDOMIZERS


GLOBAL_RANDOMIZERS = ChainMap(
    USER_RANDOMIZERS,
    SUBCLASSES_RANDOMIZERS,
    ALL_DEFAULT,
)

__all__ = [
    "GLOBAL_RANDOMIZERS",
]


_DESIGN_NOTES = """
# GLOBAL_RANDOMIZERS Master ChainMap Dictionary

## Conceptual Overview
- Type: `collections.ChainMap` Combining Mutable & Immutable Registries.
- Purpose: Provides a unified, dynamic global lookup view across all global randomizer registries.
- Role in Architecture: Serves as the primary fallback resolution map during type randomization 
  when no local context overrides are present.

## Precedence & Hierarchy Resolution
`GLOBAL_RANDOMIZERS` chains three distinct registry layers in strict order of evaluation precedence:
1. **`USER_RANDOMIZERS` (Highest Priority):** Dynamically registered exact type matches provided by users.
2. **`SUBCLASSES_RANDOMIZERS` (Middle Priority):** Inheritance-based base class registrations evaluated when exact matches fail.
3. **`ALL_DEFAULT` (Lowest Priority / Fallback):** The immutable, built-in standard library type randomizers.

## Dynamic Propagation via ChainMap
Because `collections.ChainMap` keeps live references to its underlying mappings rather than creating 
a static copy, any runtime modifications made to `USER_RANDOMIZERS` or `SUBCLASSES_RANDOMIZERS` 
(e.g., via `add_randomizer()` or `add_subclass_randomizer()`) instantly reflect in `GLOBAL_RANDOMIZERS` 
without requiring registry re-initialization.

Both `USER_RANDOMIZERS` and `SUBCLASSES_RANDOMIZERS` initialize empty, meaning initial lookups transparently 
fall straight through to `ALL_DEFAULT` with minimal overhead.
"""